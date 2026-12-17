from src.utils.inventory import split_into_stacks
import pytest

@pytest.mark.parametrize(('quantity', 'stack_size', 'expected'), [
    (45, 20, [20, 20, 5]),
    (40, 20, [20, 20]),
    (19, 20, [19]),
    (0, 20, []),
    (5, 1, [1, 1, 1, 1, 1])
], ids=['with-rest', 'ideal', 'without-rest', 'zero', 'stack-of-one'])
def test_split_into_stacks(quantity: int, stack_size: int, expected: list[int]) -> None:
    assert split_into_stacks(quantity, stack_size) == expected

def test_stack_size_auto() -> None:
    assert split_into_stacks(100) == [20, 20, 20, 20, 20]

def test_negative_quantity() -> None:
    with pytest.raises(ValueError) as err:
        split_into_stacks(-100)
    assert str(err.value) == "quantity can't be negative"