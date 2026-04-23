import telebot
from telebot import types
import random
from facts import facts_python, facts_web, facts_it

TOKEN = "8237601547:AAG_EOvqpqMcQa0yJxaIazDdtYQVqoXFKVc"

bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def send_welcome(message):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    markup.add("Факты о Python", "Факты о WEB", 'Факты об IT')
    bot.send_message(message.chat.id,
                     text='Привет! Я тестовый бот! Нажми на кнопку!',
                     reply_markup=markup)


@bot.message_handler(func=lambda message: True)
def send_fact(message):
    if "Python" in message.text:
        fact = random.choice(facts_python)
    elif "WEB" in message.text:
        fact = random.choice(facts_web)
    elif "IT" in message.text:
        fact = random.choice(facts_it)
    else:
        fact = 'Я не знаю такую команду. Нажмите на кнопку'
    bot.send_message(message.chat.id, text=fact)


bot.polling(none_stop=True)

