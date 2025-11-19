from main import (
    INTRO_MESSAGE,
    PRICE_MESSAGE,
    PROGRAM_MESSAGE,
    build_buy_keyboard,
    build_main_keyboard,
    build_program_keyboard,
)


def test_intro_contains_marathon_name():
    assert "AI Winter Content Lab" in INTRO_MESSAGE


def test_price_message_has_cta():
    assert "Нажимай ниже" in PRICE_MESSAGE


def test_program_message_placeholder():
    assert "Короткий план марафона" in PROGRAM_MESSAGE


def test_main_keyboard_structure():
    keyboard = build_main_keyboard()
    buttons = keyboard.inline_keyboard[0]
    assert buttons[0].text == "Хочу"
    assert buttons[0].callback_data == "want"
    assert buttons[1].text == "Узнать программу"
    assert buttons[1].callback_data == "program"


def test_buy_keyboard_has_payment_url():
    keyboard = build_buy_keyboard()
    button = keyboard.inline_keyboard[0][0]
    assert button.text == "Купить"
    assert button.url is not None


def test_program_keyboard_returns_to_want():
    keyboard = build_program_keyboard()
    button = keyboard.inline_keyboard[0][0]
    assert button.text == "Хочу"
    assert button.callback_data == "want"
