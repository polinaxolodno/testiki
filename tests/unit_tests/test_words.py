from src.utils.words import coins_word

def test_successful_one_coin_word() -> None:
    assert coins_word(1) == 'монета'

def test_unsuccessful_one_coin_word() -> None:
    assert coins_word(1) != 'монет'
    assert coins_word(1) != 'монеты'

def test_successful_from_two_to_four_coins_word() -> None:
    assert coins_word(2) == 'монеты'
    assert coins_word(3) == 'монеты'
    assert coins_word(4) == 'монеты'

def test_unsuccessful_from_two_to_four_coins_word() -> None:
    assert coins_word(2) != 'монет'
    assert coins_word(2) != 'монета'
    assert coins_word(3) != 'монет'
    assert coins_word(3) != 'монета'
    assert coins_word(4) != 'монет'
    assert coins_word(4) != 'монета'

def test_successful_five_and_more_coins_word() -> None:
    assert coins_word(5) == 'монет'
    assert coins_word(6) == 'монет'
    assert coins_word(7) == 'монет'
    assert coins_word(8) == 'монет'
    assert coins_word(9) == 'монет'

def test_unsuccessful_five_and_more_coins_word() -> None:
    assert coins_word(5) != 'монеты'
    assert coins_word(5) != 'монета'
    assert coins_word(6) != 'монеты'
    assert coins_word(6) != 'монета'
    assert coins_word(7) != 'монеты'
    assert coins_word(7) != 'монета'
    assert coins_word(8) != 'монеты'
    assert coins_word(8) != 'монета'
    assert coins_word(9) != 'монеты'
    assert coins_word(9) != 'монета'

def test_successful_zero_coins_word() -> None:
    assert coins_word(0) == 'монет'

def test_unsuccessful_zero_coins_word() -> None:
    assert coins_word(0) != 'монеты'
    assert coins_word(0) != 'монета'

def test_more_ten_coins_word() -> None:
    assert coins_word(11) == 'монет'
    assert coins_word(111) == 'монет'
    assert coins_word(21) == 'монета'
    assert coins_word(25) == 'монет'
    assert coins_word(1137) == 'монет'
    assert coins_word(41) == 'монета'
    assert coins_word(122) == 'монеты'