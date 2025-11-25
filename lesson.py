import telebot # сторонний модуль
from telebot import types

bot = telebot.TeleBot('8210867143:AAELHUvTSyr4mEq9Ukn98iljZBKaPp6AUDs')
# b = bot.register_next_step_handler
# @bot.message_handler(commands=['start'])
# def start(message):
#     t = f'Саламатсызбы {message.from_user.first_name}!'
#     bot.send_message(message.chat.id,t)
#     a = f'Жашыныз канчада {message.from_user.first_name}!'
#     bot.send_message(message.chat.id,a)
#     e = f'Хобин кандай {message.from_user.first_name}!'
#     bot.send_message(message.chat.id,e)
#
# @bot.message_handler(content_types=['text'])
# def set_user(message):
#     if message.text == 'Hi':
#         bot.send_message(message.chat.id,'Кандай Даир')
#     elif message.text == 'Pic':
#         bot.send_photo(message.chat.id,open('media/img/Вставленное изображение.png','rb'))
#     else:
#         bot.send_message(message.chat.id,'туура жазчы')


@bot.message_handler(commands=['start'])
def start(message):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    btn1 = types.KeyboardButton("Поздороваться")
    btn2 = types.KeyboardButton("Задать вопрос")
    markup.add(btn1, btn2)
    bot.send_message(message.chat.id,"Выберете кнопку", reply_markup=markup)
    # bot.send_message(message,text="Выбери кнопку", reply_markup=markup)

@bot.message_handler(content_types=['text'])
def func(message):
    if (message.text == "Поздороваться"):
        bot.send_message(message.chat.id,text=f'привет... {message.from_user.first_name}')

    elif(message.text == " задать вопрос"):
        markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
        btn1 = types.KeyboardButton("Кто мой создатель?")
        btn2 = types.KeyboardButton("Что я могу?")
        btn3 = types.KeyboardButton("Вернуться в главное меню!")
        markup.add(btn1,btn2,btn3)
        bot.send_message(message.chat.id,text="Выбери вопрос",reply_markup=markup)

    elif(message.text == "Вернуться в главное меню!"):
        markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
        btn1 = types.KeyboardButton("Поздороваться")
        btn2 = types.KeyboardButton("Задать вопрос?")
        markup.add(btn1,btn2)
        bot.send_message(message.chat.id,text="Вы вернулись в главное меню!",reply_markup=markup)


bot.polling(none_stop=True)







































