# -*- coding: utf-8 -*-
"""
ПИКСЕЛЬ | Компьютерный клуб — Telegram-бот техподдержки.

Python 3.11, библиотека aiogram 3.x

Установка зависимостей:
    pip install aiogram --break-system-packages

Запуск:
    1. Впиши свой токен бота в переменную BOT_TOKEN ниже (получить у @BotFather).
    2. Узнай свой Telegram ID (написать /start боту @userinfobot) и впиши
       его в список ADMIN_IDS.
    3. Запусти файл: python pixel_bot.py

Как работает админка:
    - Любое сообщение от обычного пользователя (не команда, просто текст)
      автоматически пересылается всем админам из ADMIN_IDS.
    - Чтобы ответить пользователю, админ должен сделать REPLY (свайп/ответ)
      именно на это пересланное ботом сообщение и написать текст ответа.
    - Бот сам отправит этот текст нужному пользователю.
    - Если админ напишет боту просто текст без reply — бот попросит сделать reply.

Команды бота (можно сразу отправить @BotFather через /setcommands):
    start - Главное меню
    price - Прайс и скидки
    vr - Режим работы
    geo - Адрес клуба
    support - Связь с поддержкой
"""

import asyncio
import logging

from aiogram import Bot, Dispatcher, F
from aiogram.filters import Command, CommandStart
from aiogram.types import Message
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton
from aiogram.types import BotCommand
from aiogram.enums import ChatType

# ====================== НАСТРОЙКИ ======================

BOT_TOKEN = "8962275317:AAEE9cN00wo2BFwR_TF-oaIw5zyPdyCeDdQ"  # токен от @BotFather

# ID администратора(-ов), кому будут приходить вопросы от пользователей.
# Узнать свой ID можно у бота @userinfobot — напиши ему /start.
ADMIN_IDS = [8411878656]  # впиши сюда свой Telegram ID (можно несколько через запятую)

CLUB_NAME = "ПИКСЕЛЬ"

PRICE_TEXT = (
    "💰 <b>Прайс ПИКСЕЛЬ</b>\n\n"
    "1 час — 150₽\n"
    "2 часа — 270₽ (-30% скидка)\n"
    "3 часа — 420₽ (-40% скидка)\n\n"
    "Чем дольше играешь — тем дешевле! 🎮"
)

SCHEDULE_TEXT = (
    "⏰ <b>Режим работы ПИКСЕЛЬ</b>\n\n"
    "Пн-Пт: 17:00 — 00:00\n"
    "Сб-Вс: 13:00 — 01:00\n\n"
    "Ждём тебя! 🎮"
)

GEO_TEXT = (
    "📍 <b>Где мы находимся</b>\n\n"
    "Республика Татарстан, г. Мамадыш,\n"
    "ул. Советская, дом 40, 2 этаж\n\n"
    "Заходи в гости! 🎮"
)

SUPPORT_TEXT = (
    "🛠 <b>Связь с поддержкой</b>\n\n"
    "Если у тебя вопрос, проблема со станцией или предложение — "
    "просто напиши сюда, мы ответим как можно скорее!"
)

START_TEXT = (
    f"🎮 Добро пожаловать в <b>{CLUB_NAME}</b> — компьютерный клуб!\n\n"
    "Выбери, что тебя интересует, кнопками ниже 👇"
)

# ====================== КЛАВИАТУРА ======================


def main_menu_kb() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(text="💰 Прайс", callback_data="price"),
                InlineKeyboardButton(text="⏰ Режим работы", callback_data="vr"),
            ],
            [
                InlineKeyboardButton(text="📍 Адрес", callback_data="geo"),
                InlineKeyboardButton(text="🛠 Поддержка", callback_data="support"),
            ],
        ]
    )


def back_kb() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="⬅️ Назад в меню", callback_data="back_to_menu")]
        ]
    )


# ====================== ИНИЦИАЛИЗАЦИЯ ======================

logging.basicConfig(level=logging.INFO)

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()

# Связь "ID сообщения у админа" -> "ID пользователя, который написал".
# Нужно, чтобы при reply от админа бот знал, кому отправить ответ.
# (Хранится в памяти; при перезапуске бота очищается — это ок для большинства клубов)
support_thread: dict[int, int] = {}


# ====================== ОБРАБОТЧИКИ КОМАНД ======================


@dp.message(CommandStart())
async def cmd_start(message: Message):
    await message.answer(START_TEXT, reply_markup=main_menu_kb())


@dp.message(Command("price"))
async def cmd_price(message: Message):
    await message.answer(PRICE_TEXT, reply_markup=back_kb())


@dp.message(Command("vr"))
async def cmd_schedule(message: Message):
    await message.answer(SCHEDULE_TEXT, reply_markup=back_kb())


@dp.message(Command("geo"))
async def cmd_geo(message: Message):
    await message.answer(GEO_TEXT, reply_markup=back_kb())


@dp.message(Command("support"))
async def cmd_support(message: Message):
    await message.answer(SUPPORT_TEXT, reply_markup=back_kb())


# ====================== ОБРАБОТЧИКИ КНОПОК (CALLBACK) ======================


@dp.callback_query(F.data == "price")
async def cb_price(callback):
    await callback.message.edit_text(PRICE_TEXT, reply_markup=back_kb())
    await callback.answer()


@dp.callback_query(F.data == "vr")
async def cb_schedule(callback):
    await callback.message.edit_text(SCHEDULE_TEXT, reply_markup=back_kb())
    await callback.answer()


@dp.callback_query(F.data == "geo")
async def cb_geo(callback):
    await callback.message.edit_text(GEO_TEXT, reply_markup=back_kb())
    await callback.answer()


@dp.callback_query(F.data == "support")
async def cb_support(callback):
    await callback.message.edit_text(SUPPORT_TEXT, reply_markup=back_kb())
    await callback.answer()


@dp.callback_query(F.data == "back_to_menu")
async def cb_back(callback):
    await callback.message.edit_text(START_TEXT, reply_markup=main_menu_kb())
    await callback.answer()


# ====================== ПЕРЕСЫЛКА СООБЩЕНИЙ АДМИНУ И ОТВЕТЫ ======================


def is_admin(user_id: int) -> bool:
    return user_id in ADMIN_IDS


@dp.message(F.chat.type == ChatType.PRIVATE)
async def handle_user_or_admin_message(message: Message):
    """
    Если пишет обычный пользователь -> пересылаем его сообщение всем админам.
    Если пишет админ И это reply на пересланное сообщение -> отправляем ответ юзеру.
    """

    # --- Случай 1: пишет админ, отвечая (reply) на пересланное сообщение ---
    if is_admin(message.from_user.id) and message.reply_to_message:
        original_id = message.reply_to_message.message_id
        user_id = support_thread.get(original_id)

        if user_id:
            try:
                await bot.send_message(
                    chat_id=user_id,
                    text=f"💬 <b>Ответ от поддержки {CLUB_NAME}:</b>\n\n{message.text}",
                )
                await message.reply("✅ Ответ отправлен пользователю.")
            except Exception as e:
                await message.reply(f"⚠️ Не удалось отправить ответ: {e}")
        else:
            await message.reply(
                "⚠️ Не нашёл, кому отвечать. Отвечай (reply) именно на "
                "переданное ботом сообщение пользователя."
            )
        return

    # --- Случай 2: пишет обычный пользователь (не команда, любой текст) ---
    if not is_admin(message.from_user.id):
        user = message.from_user
        username = f"@{user.username}" if user.username else "(без username)"

        forward_text = (
            f"📩 <b>Новое сообщение в поддержку</b>\n\n"
            f"От: {user.full_name} {username}\n"
            f"ID: <code>{user.id}</code>\n\n"
            f"Текст:\n{message.text}"
        )

        for admin_id in ADMIN_IDS:
            try:
                sent = await bot.send_message(chat_id=admin_id, text=forward_text)
                # запоминаем: это сообщение у админа -> привязано к этому юзеру
                support_thread[sent.message_id] = user.id
            except Exception as e:
                logging.warning(f"Не удалось переслать админу {admin_id}: {e}")

        await message.answer(
            "✅ Сообщение передано администратору клуба.\n"
            "Мы ответим как можно скорее!",
            reply_markup=main_menu_kb(),
        )
        return

    # --- Случай 3: пишет админ, но не reply (просто текст в чате с ботом) ---
    await message.answer(
        "Чтобы ответить пользователю — сделай reply на его переданное сообщение."
    )


# ====================== ЗАПУСК ======================


async def set_bot_commands():
    """Регистрирует команды в меню Telegram (значок '/' рядом с полем ввода)."""
    commands = [
        BotCommand(command="start", description="Главное меню"),
        BotCommand(command="price", description="Прайс и скидки"),
        BotCommand(command="vr", description="Режим работы"),
        BotCommand(command="geo", description="Адрес клуба"),
        BotCommand(command="support", description="Связь с поддержкой"),
    ]
    await bot.set_my_commands(commands)


async def main():
    await set_bot_commands()
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
