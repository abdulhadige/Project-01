import telebot
import requests
import random
import time

TOKEN = "8290439057:AAG9zAW3pPSwbUf82p15nug82caAW5OFQVY"
bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def send_welcome(message):
    bot.reply_to(message, "Hello! I am Abdul Hadi's Portfolio Bot!\n\nCommands:\n/start - Show menu\n/joke - Get a joke\n/calc - Calculate\n/weather - Get weather\n/about - About bot")

@bot.message_handler(commands=['joke'])
def send_joke(message):
    jokes = [
        "Why do programmers prefer dark mode? Light attracts bugs!",
        "Why did the Python programmer break up? Too many issues!",
        "How many programmers to change a bulb? None, thats hardware!"
    ]
    bot.reply_to(message, random.choice(jokes))

@bot.message_handler(commands=['calc'])
def calculate(message):
    try:
        expression = message.text.replace('/calc', '').strip()
        if not expression:
            bot.reply_to(message, "Usage: /calc 5+3")
            return
        allowed = set('0123456789+-*/()., ')
        if all(c in allowed for c in expression):
            result = eval(expression)
            bot.reply_to(message, str(expression) + " = " + str(result))
        else:
            bot.reply_to(message, "Invalid characters!")
    except:
        bot.reply_to(message, "Invalid expression. Try: /calc 5+3")

@bot.message_handler(commands=['weather'])
def get_weather(message):
    try:
        city = message.text.replace('/weather', '').strip()
        if not city:
            bot.reply_to(message, "Usage: /weather Karachi")
            return
        url = "https://wttr.in/" + city + "?format=3"
        response = requests.get(url, timeout=10)
        bot.reply_to(message, response.text)
    except:
        bot.reply_to(message, "Could not fetch weather. Try again.")

@bot.message_handler(commands=['about'])
def about(message):
    bot.reply_to(message, "Developer: Abdul Hadi\nLanguage: Python\nPlatform: Termux\nLibrary: pyTelegramBotAPI")

@bot.message_handler(func=lambda message: True)
def echo(message):
    bot.reply_to(message, "You said: " + message.text + "\n\nType /start to see commands")

print("Bot is running...")
while True:
    try:
        bot.polling(none_stop=True, timeout=60)
    except Exception as e:
        print("Connection lost. Reconnecting in 5 seconds...")
        time.sleep(5)
