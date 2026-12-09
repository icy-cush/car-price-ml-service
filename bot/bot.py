import os
import telebot
from dotenv import load_dotenv
import requests
from telebot.types import ReplyKeyboardMarkup, KeyboardButton

load_dotenv()

TOKEN = os.getenv("TOKEN")
bot = telebot.TeleBot(TOKEN)
API_URL = os.getenv("API_URL")

API_KEY = os.getenv("API_KEY")

user_data = {}


@bot.message_handler(commands=["start"])
@bot.message_handler(func=lambda message: bool(message.text) and message.text.strip().lower() == "начать сначала")
def start(message):
    markup = ReplyKeyboardMarkup(resize_keyboard=True)
    btn_start = KeyboardButton("Начать")
    markup.add(btn_start)
    bot.send_message(message.chat.id, "Привет! 👋 Я помогу прикинуть рыночную стоимость автомобиля по его параметрам — <b>марке, модели, году, пробегу и комплектации</b>.\n\nОриентируюсь на реальные объявления и похожие предложения на рынке, чтобы дать тебе честный и понятный ориентир по цене 🚗\n\nНажми на кнопку <b>«Начать»</b> ниже, чтобы приступить!🐳", parse_mode="HTML", reply_markup=markup)


@bot.message_handler(commands=["predict"])
@bot.message_handler(func=lambda message: bool(message.text) and message.text.strip().lower() == "начать")
def start_predict(message):
    user_data[message.chat.id] = {}
    markup = ReplyKeyboardMarkup(resize_keyboard=True)
    btn_restart = KeyboardButton("Начать сначала")
    markup.add(btn_restart)
    btxt = bot.send_message(message.chat.id, "Введите марку автомобиля", reply_markup=markup)
    bot.register_next_step_handler(btxt, get_brand)


def get_brand(message):
    if message.text and message.text.strip().lower() == "начать сначала":
        start(message)
        return
    user_data[message.chat.id]["brand"] = message.text
    markup = ReplyKeyboardMarkup(resize_keyboard=True)
    btn_restart = KeyboardButton("Начать сначала")
    markup.add(btn_restart)
    mtxt = bot.send_message(message.chat.id, "Введите модель автомобиля", reply_markup=markup)
    bot.register_next_step_handler(mtxt, get_model)


def get_model(message):
    if message.text and message.text.strip().lower() == "начать сначала":
        start(message)
        return
    user_data[message.chat.id]["model"] = message.text
    markup = ReplyKeyboardMarkup(resize_keyboard=True)
    btn_restart = KeyboardButton("Начать сначала")
    markup.add(btn_restart)
    ytxt = bot.send_message(message.chat.id, "Введите год выпуска автомобиля", reply_markup=markup)
    bot.register_next_step_handler(ytxt, get_year)


def get_year(message):
    if message.text and message.text.strip().lower() == "начать сначала":
        start(message)
        return
    user_data[message.chat.id]["year"] = int(message.text)
    markup = ReplyKeyboardMarkup(resize_keyboard=True)
    btn_restart = KeyboardButton("Начать сначала")
    markup.add(btn_restart)
    miltxt = bot.send_message(message.chat.id, "Введите пробег автомобиля", reply_markup=markup)
    bot.register_next_step_handler(miltxt, get_mileage)


def get_mileage(message):
    if message.text and message.text.strip().lower() == "начать сначала":
        start(message)
        return
    user_data[message.chat.id]["mileage"] = message.text
    markup = ReplyKeyboardMarkup(resize_keyboard=True)
    btn_restart = KeyboardButton("Начать сначала")
    markup.add(btn_restart)
    evtxt = bot.send_message(message.chat.id, "Введите объём двигателя", reply_markup=markup)
    bot.register_next_step_handler(evtxt, get_engine_volume)


def get_engine_volume(message):
    if message.text and message.text.strip().lower() == "начать сначала":
        start(message)
        return
    user_data[message.chat.id]["engine_volume"] = message.text
    markup = ReplyKeyboardMarkup(resize_keyboard=True)
    b_btn = KeyboardButton("Бензин")
    d_btn = KeyboardButton("Дизель")
    g_btn = KeyboardButton("Газ")
    gib_btn = KeyboardButton("Гибрид")
    btn_restart = KeyboardButton("Начать сначала")
    markup.add(b_btn, d_btn, g_btn, gib_btn)
    markup.row(btn_restart)
    ftxt = bot.send_message(message.chat.id, "Введите тип топлива авто", reply_markup=markup)
    bot.register_next_step_handler(ftxt, get_fuel)


def get_fuel(message):
    if message.text and message.text.strip().lower() == "начать сначала":
        start(message)
        return
    markup = ReplyKeyboardMarkup(resize_keyboard=True)
    btn_avt = KeyboardButton("Автомат")
    btn_mech = KeyboardButton("Механика")
    btn_restart = KeyboardButton("Начать сначала")
    markup.add(btn_avt, btn_mech)
    markup.row(btn_restart)
    user_data[message.chat.id]["fuel_type"] = message.text
    ttxt = bot.send_message(message.chat.id, "Введите тип коробки передач", reply_markup=markup)
    bot.register_next_step_handler(ttxt, get_transmission)


def get_transmission(message):
    if message.text and message.text.strip().lower() == "начать сначала":
        start(message)
        return
    markup = ReplyKeyboardMarkup(resize_keyboard=True)
    btn_sln = KeyboardButton("Куплена в салоне")
    btn_rst = KeyboardButton("Растаможена")
    btn_nrst = KeyboardButton("Не растаможена")
    btn_skip = KeyboardButton("Пропустить")
    btn_restart = KeyboardButton("Начать сначала")
    markup.add(btn_sln, btn_rst, btn_nrst, btn_skip)
    markup.row(btn_restart)
    user_data[message.chat.id]["transmission"] = message.text
    otxt = bot.send_message(message.chat.id, "Откуда автомобиль и какой у него статус?", reply_markup=markup)
    bot.register_next_step_handler(otxt, get_origin)


def get_origin(message):
    if message.text and message.text.strip().lower() == "начать сначала":
        start(message)
        return
    if message.text != "Пропустить":
        user_data[message.chat.id]["origin"] = message.text
    markup = ReplyKeyboardMarkup(resize_keyboard=True)
    btn_yes = KeyboardButton("Да")
    btn_no = KeyboardButton("Нет")
    btn_restart = KeyboardButton("Начать сначала")
    markup.add(btn_yes, btn_no)
    markup.row(btn_restart)
    fhtxt = bot.send_message(message.chat.id, "Автомобиль от первого владельца?", reply_markup=markup)
    bot.register_next_step_handler(fhtxt, get_first_hand)


def get_first_hand(message):
    if message.text and message.text.strip().lower() == "начать сначала":
        start(message)
        return
    user_data[message.chat.id]["first_hand"] = message.text
    markup = ReplyKeyboardMarkup(resize_keyboard=True)
    d2_btn = KeyboardButton("2")
    d4_btn = KeyboardButton("4")
    d6_btn = KeyboardButton("6")
    d8_btn = KeyboardButton("8")
    btn_restart = KeyboardButton("Начать сначала")
    markup.add(d2_btn, d4_btn, d6_btn, d8_btn)
    markup.row(btn_restart)
    dtxt = bot.send_message(message.chat.id, "Сколько дверей у автомобиля?", reply_markup=markup)
    bot.register_next_step_handler(dtxt, get_doors)


def get_doors(message):
    if message.text and message.text.strip().lower() == "начать сначала":
        start(message)
        return
    user_data[message.chat.id]["doors"] = message.text
    markup = ReplyKeyboardMarkup(resize_keyboard=True)
    btn_yes = KeyboardButton("Да")
    btn_no = KeyboardButton("Нет")
    btn_restart = KeyboardButton("Начать сначала")
    markup.add(btn_yes, btn_no)
    markup.row(btn_restart)
    actxt = bot.send_message(message.chat.id, "Есть кондиционер / климат-контроль?", reply_markup=markup)
    bot.register_next_step_handler(actxt, get_air_conditioning)


def get_air_conditioning(message):
    if message.text and message.text.strip().lower() == "начать сначала":
        start(message)
        return
    user_data[message.chat.id]["air_conditioning"] = message.text
    markup = ReplyKeyboardMarkup(resize_keyboard=True)
    btn_yes = KeyboardButton("Да")
    btn_no = KeyboardButton("Нет")
    btn_restart = KeyboardButton("Начать сначала")
    markup.add(btn_yes, btn_no)
    markup.row(btn_restart)
    awtxt = bot.send_message(message.chat.id, "Есть литые диски?", reply_markup=markup)
    bot.register_next_step_handler(awtxt, get_alloy_wheels)


def get_alloy_wheels(message):
    if message.text and message.text.strip().lower() == "начать сначала":
        start(message)
        return
    user_data[message.chat.id]["alloy_wheels"] = message.text
    markup = ReplyKeyboardMarkup(resize_keyboard=True)
    btn_yes = KeyboardButton("Да")
    btn_no = KeyboardButton("Нет")
    btn_restart = KeyboardButton("Начать сначала")
    markup.add(btn_yes, btn_no)
    markup.row(btn_restart)
    pstxt = bot.send_message(message.chat.id, "Есть датчики парковки?", reply_markup=markup)
    bot.register_next_step_handler(pstxt, get_parking_sensors)


def get_parking_sensors(message):
    if message.text and message.text.strip().lower() == "начать сначала":
        start(message)
        return
    user_data[message.chat.id]["parking_sensors"] = message.text
    markup = ReplyKeyboardMarkup(resize_keyboard=True)
    btn_yes = KeyboardButton("Да")
    btn_no = KeyboardButton("Нет")
    btn_restart = KeyboardButton("Начать сначала")
    markup.add(btn_yes, btn_no)
    markup.row(btn_restart)
    cctxt = bot.send_message(message.chat.id, "Есть круиз-контроль?", reply_markup=markup)
    bot.register_next_step_handler(cctxt, get_cruise_control)


def get_cruise_control(message):
    if message.text and message.text.strip().lower() == "начать сначала":
        start(message)
        return
    user_data[message.chat.id]["cruise_control"] = message.text
    markup = ReplyKeyboardMarkup(resize_keyboard=True)
    btn_yes = KeyboardButton("Да")
    btn_no = KeyboardButton("Нет")
    btn_restart = KeyboardButton("Начать сначала")
    markup.add(btn_yes, btn_no)
    markup.row(btn_restart)
    srtxt = bot.send_message(message.chat.id, "Есть люк в крыше?", reply_markup=markup)
    bot.register_next_step_handler(srtxt, get_sunroof)


def get_sunroof(message):
    if message.text and message.text.strip().lower() == "начать сначала":
        start(message)
        return
    user_data[message.chat.id]["sunroof"] = message.text
    car_data = user_data[message.chat.id]
    headers = {"X-API-Key": API_KEY}
    response = requests.post(API_URL, json=car_data , headers = headers)

    markup = ReplyKeyboardMarkup(resize_keyboard=True)
    new_iter_btn = KeyboardButton("Начать")
    nb = KeyboardButton("Начать сначала")
    markup.add(new_iter_btn , nb)

    if response.status_code == 200:
        price = response.json()["predicted_price"]
        bot.send_message(message.chat.id, f"Готово! Оценка для <b>{car_data['brand']} {car_data['model']} ({car_data['year']} года выпуска)</b> выполнена.\n\nИсходя из параметров автомобиля и похожих объявлений на рынке, его ориентировочная стоимость составляет: <b><code>{price} ₽</code></b>\n\nЧтобы рассчитать другую машину, нажми «Начать».🐳", parse_mode="HTML", reply_markup=markup)
    else:
        bot.send_message(message.chat.id, f"Ошибка сервера ({response.status_code}): {response.text}", reply_markup=markup)


@bot.message_handler(content_types=["text", "photo", "sticker", "voice"])
def message_user(message):
    bot.send_message(message.chat.id, "Нажми на кнопку «Начать» ниже, чтобы приступить!")


if __name__ == "__main__":
    print("Бот запущен")
    bot.infinity_polling()