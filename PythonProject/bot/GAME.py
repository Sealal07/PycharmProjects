import asyncio
import random
from aiogram import (Bot,
                    Dispatcher,
                    types)
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import (State,
                               StatesGroup)
from aiogram.fsm.storage.memory import MemoryStorage

API_TOKEN = '8250782609:AAFKaAtf04SD49fSfU_t3SSjr_ty2-iXEC4'

bot = Bot(API_TOKEN)
storage = MemoryStorage()
dp = Dispatcher(storage=storage)

@dp.message(Command('start'))
async def start(message: types.Message):
    keyboard = types.InlineKeyboardMarkup(
        inline_keyboard=[
           [types.InlineKeyboardButton(
               text='🎲Бросить кости',
               callback_data='roll_dice'
           )],
            [types.InlineKeyboardButton(
                text='🔄Новая игра',
                callback_data='new_game'
            )]
        ]
    )

    await message.answer(
        'Добро пожаловать в игру Игральный кости'
        'Правила:\n'
        '1.Вы и бот по очереди бросаете кости\n'
        '2.Побеждает тот, у кого сумма очков больше\n'
        '3.У каждого игрока два кубика',
        reply_markup=keyboard
    )

async def main():
    print('Бот запущен')
    await dp.start_polling(bot)

asyncio.run(main())