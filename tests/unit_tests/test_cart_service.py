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
