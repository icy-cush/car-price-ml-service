import os
import telebot
from dotenv import load_dotenv
import requests

load_dotenv()

TOKEN = os.getenv("TOKEN")
bot = telebot.TeleBot(TOKEN)
API_URL = os.getenv("API_URL")

user_data = {}



@bot.message_handler(commands=["start"])
def start(message):
    bot.send_message(message.chat.id, "Привет! Я бот для оценки стоимости авто, нажми на кнопку predict , чтобы приступить.")

@bot.message_handler(commands=["predict"])
def start_predict(message):
    user_data[message.chat.id] = {}
    btxt = bot.send_message(message.chat.id , "Введите марку автомобиля")
    bot.register_next_step_handler(btxt , get_brand)

def get_brand(message):
    user_data[message.chat.id]["brand"] = message.text
    mtxt = bot.send_message(message.chat.id , "Введите модель автомобиля")
    bot.register_next_step_handler(mtxt , get_model)

def get_model(message):
    user_data[message.chat.id]["model"] = message.text
    ytxt = bot.send_message(message.chat.id , "Введите год выпуска автомобиля")
    bot.register_next_step_handler(ytxt , get_year)

def get_year(message):
    user_data[message.chat.id]["year"] = int(message.text)
    miltxt = bot.send_message(message.chat.id , "Введите пробег автомобиля")
    bot.register_next_step_handler(miltxt , get_mileage)

def get_mileage(message):
    user_data[message.chat.id]["mileage"] = message.text
    evtxt = bot.send_message(message.chat.id , "Введите обьём двигателя")
    bot.register_next_step_handler(evtxt , get_engine_volume)

def get_engine_volume(message):
    user_data[message.chat.id]["engine_volume"] = message.text
    ftxt = bot.send_message(message.chat.id , "Введите тип топлива авто(Бензин/Дизель т.д)")
    bot.register_next_step_handler(ftxt , get_fuel)

def get_fuel(message):
    user_data[message.chat.id]["fuel_type"] = message.text
    ttxt = bot.send_message(message.chat.id , "Введите тип каробки передач(Автомат/механика)")
    bot.register_next_step_handler(ttxt , get_transmission)

def get_transmission(message):
    user_data[message.chat.id]["transmission"] = message.text
    bot.send_message(message.chat.id, "Все данные собраны!")
    car_data = user_data[message.chat.id]
    response = requests.post(API_URL , json = car_data)
    price = response.json()["predicted_price"]
    bot.send_message(message.chat.id , price)
    

    
    
    






if __name__ == "__main__":
    print("Бот запущен")
    bot.infinity_polling()
