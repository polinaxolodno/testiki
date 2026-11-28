from src.utils.words import coins_word

def test_successful_one_coin_word() -> None:
    assert coins_word(1) == 'монета'

def test_unsuccessful_one_coin_word() -> None:
    assert coins_word(1) != 'монет'
    assert coins_word(1) != 'монеты'

# def test_successful_from_two_to_four_coins_word() -> None:
#