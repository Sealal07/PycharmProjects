import logging
import asyncio
from aiogram import Bot, Dispatcher, types, F
from aiogram.filters import CommandStart
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton, CallbackQuery, Message

logging.basicConfig(level=logging.INFO)

API_TOKEN = '8250782609:AAFKaAtf04SD49fSfU_t3SSjr_ty2-iXEC4'


bot = Bot(token=API_TOKEN)
dp = Dispatcher()


@dp.message(CommandStart())
async def send_welcome(message: Message):
    keyboard = InlineKeyboardMarkup(inline_keyboard=[
        [
            InlineKeyboardButton(
                text="Нажми меня! (Callback)",
                callback_data="pressed_demo_button"
            )
        ]
    ])

    await message.reply(
        "Привет! Я твой бот.\n"
        "Попробуй отправить мне любой текст или нажми кнопку ниже.",
        reply_markup=keyboard,
    )



@dp.callback_query(F.data == "pressed_demo_button")
async def process_callback_button(call: CallbackQuery):
    await call.answer(
        text="Спасибо за нажатие! Это CallbackQuery.",
        show_alert=False
    )

    await call.message.edit_text(
        "Кнопка нажата!CallbackQuery успешно обработан."
    )


@dp.message()
async def echo_message(message: Message):
    await message.answer(f"Ты сказал: {message.text}")


async def main():
    await dp.start_polling(bot)


if __name__ == '__main__':
    print("Бот запущен. Нажмите Ctrl+C для остановки.")
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("Бот остановлен.")