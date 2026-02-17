import telebot
from dotenv import load_dotenv
import os

load_dotenv()


TOKEN = os.getenv('TOKEN')
bot = telebot.TeleBot(TOKEN)
print("Бот запущено!!")


@bot.message_handler(commands=['start'])
def start(message):
    bot.send_message(message.chat.id, f"І тобі привіт! {message.from_user.first_name}")

@bot.message_handler(content_types=['text'])
def handle_text(message):
    bot.send_message(message.chat.id, "Шо ти мені там пишеш, га?")


bot.infinity_polling()