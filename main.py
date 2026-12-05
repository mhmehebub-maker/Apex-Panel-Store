import telebot
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton

TOKEN = '9017668342:AAHSCs0hVtt6rCK_nF0spoL-7QAfBT88X9I'
bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def send_welcome(message):
    markup = InlineKeyboardMarkup()
    b1 = InlineKeyboardButton(' 🛒 Buy Now', callback_data='buy')
    b2 = InlineKeyboardButton(' 📁 My Orders', callback_data='orders')
    b3 = InlineKeyboardButton(' 👤 Profile', callback_data='profile')
    b4 = InlineKeyboardButton(' 📞 Support', callback_data='support')
    markup.add(b1, b2)
    markup.add(b3, b4)
    bot.send_photo(message.chat.id, 'https://ibb.co/NgLYvvqR', caption='Welcome to Apex Panel Store!', reply_markup=markup)

bot.infinity_polling()
