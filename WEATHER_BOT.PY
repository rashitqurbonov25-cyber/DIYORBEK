import telebot
from telebot import types
import requests

BOT_TOKEN = "7948387214:AAFZeYntm9oWIGwb6n3OOrB3fARvO9TgVF4"
WEATHER_API = "225929df16822319e0bdb44d1c82fb64"

bot = telebot.TeleBot(BOT_TOKEN)

# 🇺🇿 TO‘LIQ O‘ZBEKISTON
regions = {

    "Toshkent shahri": {
        "Bektemir": "Tashkent",
        "Mirzo Ulug‘bek": "Tashkent",
        "Yunusobod": "Tashkent",
        "Chilonzor": "Tashkent",
        "Sergeli": "Tashkent",
        "Shayxontohur": "Tashkent",
        "Yakkasaroy": "Tashkent"
    },

    "Toshkent viloyati": {
        "Angren": "Angren",
        "Chirchiq": "Chirchiq",
        "Olmaliq": "Almalyk",
        "Bekobod": "Bekobod",
        "Bo‘ka": "Buka",
        "Parkent": "Parkent",
        "Yangiyo‘l": "Yangiyul",
        "Zangiota": "Tashkent",
        "Qibray": "Tashkent"
    },

    "Andijon viloyati": {
        "Andijon": "Andijan",
        "Asaka": "Asaka",
        "Xonobod": "Khanabad",
        "Marhamat": "Marhamat",
        "Oltinko‘l": "Andijan",
        "Baliqchi": "Andijan"
    },

    "Farg‘ona viloyati": {
        "Farg‘ona": "Fergana",
        "Qo‘qon": "Kokand",
        "Marg‘ilon": "Margilan",
        "Rishton": "Rishtan",
        "Oltiariq": "Fergana"
    },

    "Namangan viloyati": {
        "Namangan": "Namangan",
        "Chust": "Chust",
        "Pop": "Pop",
        "Uchqo‘rg‘on": "Uchkurgan"
    },

    "Samarqand viloyati": {
        "Samarqand": "Samarkand",
        "Kattaqo‘rg‘on": "Kattakurgan",
        "Urgut": "Urgut",
        "Payariq": "Samarkand"
    },

    "Buxoro viloyati": {
        "Buxoro": "Bukhara",
        "G‘ijduvon": "Gijduvan",
        "Kogon": "Kogon",
        "Qorako‘l": "Karakul"
    },

    "Navoiy viloyati": {
        "Navoiy": "Navoi",
        "Zarafshon": "Zarafshan",
        "Uchquduq": "Uchkuduk"
    },

    "Qashqadaryo viloyati": {
        "Qarshi": "Karshi",
        "Shahrisabz": "Shahrisabz",
        "G‘uzor": "Guzar",
        "Koson": "Karshi"
    },

    "Surxondaryo viloyati": {
        "Termiz": "Termez",
        "Denov": "Denau",
        "Sherobod": "Termez"
    },

    "Xorazm viloyati": {
        "Urganch": "Urgench",
        "Xiva": "Khiva",
        "Hazorasp": "Urgench"
    },

    "Qoraqalpog‘iston": {
        "Nukus": "Nukus",
        "Taxiatosh": "Tahiatash",
        "Chimboy": "Nukus",
        "Qo‘ng‘irot": "Nukus"
    }
}

user_region = {}

# ▶ START
@bot.message_handler(commands=['start'])
def start(message):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    for region in regions:
        markup.add(region)

    bot.send_message(
        message.chat.id,
        "🇺🇿 Viloyatingizni tanlang:",
        reply_markup=markup
    )

# ▶ VILOYAT TANLANDI
@bot.message_handler(func=lambda msg: msg.text in regions)
def choose_region(message):
    user_region[message.chat.id] = message.text

    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    for district in regions[message.text]:
        markup.add(district)

    markup.add("⬅ Orqaga")

    bot.send_message(
        message.chat.id,
        "🏘 Tuman / shaharni tanlang:",
        reply_markup=markup
    )

# ▶ ORQAGA
@bot.message_handler(func=lambda msg: msg.text == "⬅ Orqaga")
def back(message):
    start(message)

# ▶ OB-HAVO
@bot.message_handler(func=lambda msg: msg.chat.id in user_region and msg.text in regions[user_region[msg.chat.id]])
def weather(message):
    region = user_region[message.chat.id]
    district = message.text
    city = regions[region][district]

    url = (
        f"https://api.openweathermap.org/data/2.5/weather"
        f"?q={city}&appid={WEATHER_API}&units=metric&lang=uz"
    )

    res = requests.get(url)
    data = res.json()

    if res.status_code != 200:
        bot.send_message(message.chat.id, "❌ Ob-havo topilmadi")
        return

    text = (
        f"📍 {district}, {region}\n"
        f"🌡 Harorat: {data['main']['temp']}°C\n"
        f"🤔 His etilishi: {data['main']['feels_like']}°C\n"
        f"💧 Namlik: {data['main']['humidity']}%\n"
        f"☁ Holat: {data['weather'][0]['description']}"
    )

    bot.send_message(message.chat.id, text)

bot.polling()
