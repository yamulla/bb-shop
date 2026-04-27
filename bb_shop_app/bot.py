import asyncio

from aiogram import Bot, Dispatcher, F
from aiogram.filters import CommandStart
from aiogram.types import (
    KeyboardButton,
    Message,
    ReplyKeyboardMarkup,
    WebAppInfo,
)

# Укажи свой токен бота
API_TOKEN = "PASTE_YOUR_BOT_TOKEN_HERE"

# Укажи Telegram ID администратора (друга), которому пересылать заказы
ADMIN_ID = 123456789

# Ссылка на твой Web App (пока заглушка)
WEB_APP_URL = "https://your-web-app-link-here"

dp = Dispatcher()


@dp.message(CommandStart())
async def cmd_start(message: Message) -> None:
    open_shop_button = KeyboardButton(
        text="Открыть магазин",
        web_app=WebAppInfo(url=WEB_APP_URL),
    )
    keyboard = ReplyKeyboardMarkup(
        keyboard=[[open_shop_button]],
        resize_keyboard=True,
    )

    await message.answer(
        "Привет! Нажми кнопку ниже, чтобы открыть магазин.",
        reply_markup=keyboard,
    )


@dp.message(F.web_app_data)
async def web_app_data_handler(message: Message, bot: Bot) -> None:
    data = message.web_app_data.data

    # Пользователь получает подтверждение, что данные пришли
    await message.answer("Заказ получен! Передаю администратору.")

    # Пересылаем данные заказа администратору
    await bot.send_message(
        chat_id=ADMIN_ID,
        text=(
            "Новый заказ из Web App:\n"
            f"Пользователь: {message.from_user.full_name} (@{message.from_user.username})\n"
            f"User ID: {message.from_user.id}\n"
            f"Данные: {data}"
        ),
    )


async def main() -> None:
    bot = Bot(token=API_TOKEN)
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
