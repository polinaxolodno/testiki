from src.utils.slug import slugify

import pytest

def test_slugify() -> None:
    assert slugify('Дубинка') == 'dubinka'
    assert slugify('Железные перчатки') == 'zheleznye-perchatki'

@pytest.mark.parametrize(('title', 'expected'), [
        ('320450', '320450'),
        ('', 'item'),
        (' ', 'item'),
        ('*^%*%**^', 'item'),
        ('ПОЯС', 'poyas'),
        ('артём', 'artem')
    ], ids=['only numbers', 'empty', 'space', 'only simbols', 'only capital letters',
            'letter - ё'])
def test_slugify(title: str, expected: str) -> None:
    assert slugify(title) == expected