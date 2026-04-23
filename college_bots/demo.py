from aiogram import (Bot,
                     Dispatcher,
                     types, F)
import asyncio
from aiogram.filters import CommandStart
from aiogram.types import (InlineKeyboardButton,
                           InlineKeyboardMarkup,
                           Message, CallbackQuery)


TOKEN = '8250782609:AAFKaAtf04SD49fSfU_t3SSjr_ty2-iXEC4'
bot = Bot(TOKEN)
dp = Dispatcher()

@dp.message(CommandStart())
async def welcome(message: Message):
    keyboard = InlineKeyboardMarkup(inline_keyboard=[
            [InlineKeyboardButton(
                text='нажми меня',
                callback_data='demo'
            )]] )
    await message.answer(
        text='отправь любой текст или нажми кнопку',
        reply_markup=keyboard
    )

@dp.callback_query(F.data=='demo')
async def press_btn(call: CallbackQuery):
    await call.answer(
        text='это было нажатие кнопки',
        show_alert=False
    )
    await call.message.edit_text(
        'CallbackQuery обработан'
    )

@dp.message()
async def echo(message: Message):
    await message.answer(
        f'Ты сказал: **{message.text}**',
        parse_mode='Markdown'
    )


# запуск бота
async def main():
    await dp.start_polling(bot)

if __name__ == '__main__':
    asyncio.run(main())