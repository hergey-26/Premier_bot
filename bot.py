import telebot

# Ton token ici
TOKEN = '8166085526:AAEeLW-f9LDd-Kq4Z7CLK6LvmQ5uCKVTUZw'

bot = telebot.TeleBot(TOKEN)

@bot.message_handler(func=lambda message: True)
def echo_all(message):
    bot.reply_to(message, message.text)

bot.infinity_polling()
