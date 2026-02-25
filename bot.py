import telebot
from datetime import datetime

TOKEN = "8437772883:AAFCySw89oWU2CYBoYx-YrBWg6Hv_bASEq4"

bot = telebot.TeleBot(TOKEN)
orders = {}

def calculate_price(qty):
    if qty >= 10:
        return 420
    elif qty >= 5:
        return 230
    elif qty >= 3:
        return 140
    else:
        return qty * 60

@bot.message_handler(commands=['start'])
def start(msg):
    bot.reply_to(msg,"Witaj! Napisz /zamow aby złożyć zamówienie")

@bot.message_handler(commands=['zamow'])
def order(msg):
    bot.reply_to(msg,"Podaj ilość produktu:")
    bot.register_next_step_handler(msg,get_qty)

def get_qty(msg):
    try:
        qty=int(msg.text)
        price=calculate_price(qty)
        order_id=f"{msg.from_user.id}/{datetime.now().strftime('%d%m%Y')}"
        orders[order_id]=price
        bot.send_message(msg.chat.id,f"Zamówienie przyjęte\nCena: {price} zł\nNr: {order_id}")
    except:
        bot.send_message(msg.chat.id,"Podaj liczbę")

bot.infinity_polling()
