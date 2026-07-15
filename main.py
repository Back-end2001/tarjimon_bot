import telebot
from deep_translator import GoogleTranslator
from dotenv import load_dotenv
import os
load_dotenv()
token = os.getenv("BOT_TOKEN")
bot = telebot.TeleBot(token)

@bot.message_handler(commands=['start'])
def start(message):
    bot.reply_to(
        message,
        """Assalomu alaykum!

Men tarjimon botman.

Buyruqlar:
/uz - Inglizcha → O'zbekcha
/en - O'zbekcha → Inglizcha
"""
    )

users = {}

@bot.message_handler(commands=['uz'])
def uz(message):
    users[message.chat.id] = "uz"
    bot.send_message(message.chat.id, "Tarjima uchun inglizcha matn yuboring.")

@bot.message_handler(commands=['en'])
def en(message):
    users[message.chat.id] = "en"
    bot.send_message(message.chat.id, "Tarjima uchun o'zbekcha matn yuboring.")

@bot.message_handler(func=lambda message: True)
def translate(message):
    lang = users.get(message.chat.id)

    if lang is None:
        bot.reply_to(message, "Avval /uz yoki /en buyrug'ini tanlang.")
        return

    try:
        if lang == "uz":
            result = GoogleTranslator(
                source='en',
                target='uz'
            ).translate(message.text)

        elif lang == "en":
            result = GoogleTranslator(
                source='uz',
                target='en'
            ).translate(message.text)

        bot.reply_to(message, result)

    except Exception as e:
        bot.reply_to(message, f"Xatolik:\n{e}")

print("Bot ishga tushdi...")

bot.infinity_polling()