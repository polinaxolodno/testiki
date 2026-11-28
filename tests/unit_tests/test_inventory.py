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
