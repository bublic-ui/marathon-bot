"""Main module combining FastAPI app and Telegram bot."""

import asyncio
import logging
import os
from typing import Tuple

from fastapi import FastAPI

from aiogram import Bot, Dispatcher, F
from aiogram.filters import CommandStart
from aiogram.types import (
    CallbackQuery,
    InlineKeyboardButton,
    InlineKeyboardMarkup,
    Message,
)

logging.basicConfig(level=logging.INFO)

# ---------------------------------------------------------------------------
# FastAPI application
# ---------------------------------------------------------------------------
app = FastAPI()


@app.get("/")
def read_root():
    return {"message": "AI Winter Content Lab bot is live"}


# ---------------------------------------------------------------------------
# Telegram bot configuration
# ---------------------------------------------------------------------------
TELEGRAM_BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN", "7964794987:AAEhtyfvsmdvxTdk41cp1H9Uds7_IT_WH4c")
PAYMENT_URL = os.getenv("PAYMENT_URL", "https://example.com/buy")

INTRO_MESSAGE = (
    "Привет! 🤍\n"
    "Супер, что ты заглянула — давай сразу сделаем контент сильнее.\n"
    "*Контент-марафон* “AI Winter Content Lab” — 14 дней, которые прокачают твой "
    "визуал, креативность и научат использовать AI так, чтобы твой контент "
    "выделялся среди конкурентов.\n\n"
    "Ты получишь:\n"
    "• 7 заданий (AI + визуал + рилс)\n"
    "• Чёткие инструкции, примеры и разборы\n"
    "• Формат “теория-практика” — делать будет легко\n"
    "• Заметный результат уже в первую неделю\n\n"
    "Жми «Хочу», чтобы присоединиться, или «Узнать программу», чтобы посмотреть расписание."
)

PRICE_MESSAGE = (
    "Супер, значит ты готова сделать контент сильнее уже в этом декабре.\n"
    "Дальше цена только растёт — и ты это знаешь 😉\n\n"
    "Нажимай ниже и присоединяйся 👇"
)

PROGRAM_MESSAGE = (
    "🗓 Короткий план марафона\n\n"
    "— Съёмка без хаоса: свет, композиция, кадрирование — чтобы твой контент выглядел "
    "эстетично сразу.\n"
    "— Твоя личность в кадре: смысл, подача, уверенность, движения — снимаешь так, что "
    "хочется смотреть.\n"
    "— Reels, которые работают: два больших модуля — структура, истории, ракурсы, "
    "монтаж.\n"
    "— AI для контента: идеи, мудборды, образы и создание уникального визуала за минуты.\n"
    "— Тренды 2025: только то, что даст тебе преимущество в ленте.\n"
    "— Упаковка профиля + портфолио: собираем лучшие работы, делаем красивую подачу и "
    "системный фид.\n\n"
    "Если остались вопросы, можешь написать 🫴🏼 @onlyeliz"
)


def build_main_keyboard() -> InlineKeyboardMarkup:
    """Клавиатура «Хочу» / «Узнать программу»."""
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(text="Хочу", callback_data="want"),
                InlineKeyboardButton(text="Узнать программу", callback_data="program"),
            ]
        ]
    )


def build_buy_keyboard() -> InlineKeyboardMarkup:
    """Кнопка перехода на оплату."""
    return InlineKeyboardMarkup(
        inline_keyboard=[[InlineKeyboardButton(text="Купить", url=PAYMENT_URL)]]
    )


def build_program_keyboard() -> InlineKeyboardMarkup:
    """Кнопка возврата к ветке «Хочу»."""
    return InlineKeyboardMarkup(
        inline_keyboard=[[InlineKeyboardButton(text="Хочу", callback_data="want")]]
    )


def setup_bot() -> Tuple[Bot, Dispatcher]:
    """Создаёт экземпляры бота и диспетчера, регистрирует хендлеры."""
    bot = Bot(token=TELEGRAM_BOT_TOKEN)
    dp = Dispatcher()

    @dp.message(CommandStart())
    async def send_welcome(message: Message) -> None:
        await message.answer(
            INTRO_MESSAGE, reply_markup=build_main_keyboard(), parse_mode="Markdown"
        )

    @dp.callback_query(F.data == "want")
    async def handle_want(callback_query: CallbackQuery) -> None:
        await callback_query.answer()
        await callback_query.message.answer(
            PRICE_MESSAGE, reply_markup=build_buy_keyboard()
        )

    @dp.callback_query(F.data == "program")
    async def handle_program(callback_query: CallbackQuery) -> None:
        await callback_query.answer()
        await callback_query.message.answer(
            PROGRAM_MESSAGE, reply_markup=build_program_keyboard()
        )

    return bot, dp


async def run_bot() -> None:
    """Запуск бота (вызывается вручную)."""
    bot, dp = setup_bot()
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(run_bot())
