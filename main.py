import telebot
from telebot import types
from flask import Flask
import threading
import os

TOKEN = '8734797539:AAGvStZGm5azQFPoJmaPFZVgDLdzEh78j_w'
bot = telebot.TeleBot(TOKEN)
app = Flask(__name__)

@app.route('/')
def home():
    return "Bot Aktif!"

def run_web():
    app.run(host='0.0.0.0', port=int(os.environ.get('PORT', 5000)))

@bot.message_handler(commands=['start'])
def start(message):
    markup = types.InlineKeyboardMarkup(row_width=1)
    markup.add(
        types.InlineKeyboardButton("GL4.4 SKİN OBB CONFIG!!(64 BİT)", callback_data='btn1'),
        types.InlineKeyboardButton("165 FPS+İPAD VIEW CONFIG!!(64BİT)", callback_data='btn2'),
        types.InlineKeyboardButton("OTO AİM!..(64 BİT)", callback_data='btn3')
    )
    bot.send_message(message.chat.id, "⚡️ L O N E X  S Y S T E M ⚡️\n\nAşağıdan seçimini yap:", reply_markup=markup)

@bot.callback_query_handler(func=lambda call: True)
def callback_query(call):
    bot.answer_callback_query(call.id)
    if call.data == 'btn2':
        dosya_id = "BQACAgQAAxkBAAOQai886QHsUpwquNpnN9_xT_3fpBcAAgkgAALp5HlRjTusbCR4a1Y8BA"
        aciklama = ("4.4GL,KR 165FPS+İPAD VİEW.zip\n\nİÇİNDEKİLER👇🌹\nİPHONE AKICILIK🚀\n165FPS ALL PHONE📱\nİPAD VİEW📺\n\nMUSTİ FARKIYLA!!😍\nŞİKAYET vb.İÇİN\nİNSTAGRAM; mustii63x")
        bot.send_document(call.message.chat.id, dosya_id, caption=aciklama)

if __name__ == '__main__':
    threading.Thread(target=run_web).start()
    bot.infinity_polling()
