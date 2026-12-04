from src.schema.shop.cart import CartItemInput, CartInput
from src.service.shop.cart import CartService
import pytest
from src.exception.common import BadRequestException

def make_cart(*prices: int, promo_code: str| None = None) -> CartInput:
    items = [CartItemInput(title=f"Товар {i}", price = price, quantity = 1) for i, price in enumerate(prices)]
    return CartInput(items = items, promo_code = promo_code)

class TestCartService:

    def test_delivery_is_paid_for_small_cart(self):
        result = CartService.calculate(make_cart(40))
        assert result.delivery == 15
        assert result.total == 55

    def test_delivery_is_paid_for_large_cart(self):
        result = CartService.calculate(make_cart(55, 45))
        assert result.delivery == 0
        assert result.total == 100

    def test_delivery_with_promo_code(self):
        result = CartService.calculate(make_cart(100, promo_code='HERO10'))
        assert (result.subtotal, result.discount, result.delivery, result.total) == (100, 10, 15, 105)

    def test_unknown_promo_code(self):
        with pytest.raises(BadRequestException) as e:
            CartService.calculate(make_cart(100, promo_code='HERO100'))
        assert e.value.status_code == 400
        assert e.value.detail == "Unknown promo code: HERO100"

# Одним параметризованным тестом проверь subtotal, discount, delivery и total для случаев:
    #
    # 99, 100 и 101 золотой без промокода;
    # 120 золотых с DRAGON25 (скидка считается до доставки);
    # 25 и 35 золотых с HERO10. Посчитай скидку на бумаге до запуска.
    @pytest.mark.parametrize(('prices', 'promo_code', 'expected'), [
        (99, None, (99, 0, 15, 114)),
        (100, None, (100, 0, 0, 100)),
        (101, None, (101, 0, 0, 101)),
        (120, 'DRAGON25', (120, 30, 15, 105)),
        (25, 'HERO10', (25, 2, 15, 38)), #почему здесь округление до 2, а во втором до 4
        (35, 'HERO10', (35, 4, 15, 46))
    ], ids=['promo_code is None + delivery', 'promo_code is None + delivery', 'promo_code is None + delivery = 0',
            'with promo_code + delivery after discount', 'discount is float', 'discount is float'])
    def test_all_costs(self, prices, promo_code, expected) -> None:
        result = CartService.calculate(make_cart(prices, promo_code= promo_code))
        assert (result.subtotal, result.discount, result.delivery, result.total) == expected