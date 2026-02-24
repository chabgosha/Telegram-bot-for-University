import telebot
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton, ReplyKeyboardMarkup

# Токен хранить его в секрете
bot = telebot.TeleBot('7063907392:AAE4VgPkUwz_IRjL4QttGL5M2SyvW7sX58o')

#@bot.message_handler(commands=['site'])
#def site(message):
 #   bot.send_message(message.chat.id, 'Посетите нашу группу в ВК: https://vk.com/startuniversity')

#@bot.message_handler(commands=['website'])
#def site(message):
 #   bot.send_message(message.chat.id, 'Посетите наш сайт: https://priem.guap.ru')

@bot.message_handler(commands=['start'])
def site(message):
    help_text = (
        "Мы рады приветствовать вас среди наших потенциальных студентов. Уверены, что учеба у нас откроет перед вами множество возможностей для личного и профессионального роста. Чтобы узнать больше о жизни и учебе в нашем университете!\n"
        "\n"
        "/Вот все возможные команды:\n"
        "/info - Направления ФПТИ ГУАП\n"
        "/priem - Информация о приемной комиссии\n"
        "/chatsite - Наши чаты и сайты\n"
        "\n"
        "С нетерпением ждем встречи с вами и готовы ответить на любые ваши вопросы!\n"
        "\n"
        "С уважением, \n"
        "Команда приемной комиссии института ФПТИ"
    )
    bot.send_message(message.chat.id, help_text)

@bot.message_handler(commands=['priem'])
def site(message):
    help_text = (
        "Контакты ответственного за приём:\n"
        "\n"
        "ФИО:\n"
        "Чабаненко Александр Валерьевич\n"
        "\n"
        "Телефон:\n"
        "+7 991 028-93-54\n"
        '\n'
        "Электронная почта:\n"
        "fpti@guap.ru\n"
        "\n"
        "Адрес:\n"
        "Санкт - Петербург, ул.Якубовича, д. 26\n"
        "\n"
        "Режим работы:\n"
        "ПН–ПТ — с 10:00 до 18:00\n"
        "СБ–ВС — выходные дни\n"
        "\n"
        "Подать документы онлайн:\n"
        "https://enter.guap.ru/\n"
        "\n"
        "\n"
        "Документы, необходимые для поступления:\n"
        "\n"
        "1.Паспорт и его ксерокопия\n"
        "2.ИНН и СНИЛС\n"
        "3.Аттестат о полном среднем образовании или диплом о среднем профессиональном образовании\n"
        "4.6 фотографий размером 3х4\n"
        "5.Медицинская справка 086У\n"
        "6.Документ об отношении к воинской обязанности (для мужчин)\n"
        "7.ЕГЭ, необходимые для поступления на направления и профили"
    )
    bot.send_message(message.chat.id, help_text)

@bot.message_handler(commands=['info'])
def help(message):
    help_text = (
        "Вот список направлений:\n"
        "\n"
        "/applied_math_physics - прикладная математика и физика 03.03.01\n" 
        "\n"
        "/applied_computing - прикладная информатика 09.03.03\n"
        "\n"
        "/technosphere_safety - техносферная безопасность 20.03.01\n"
        "\n"
        "/standardization - стандартизация и метрология 27.03.01\n"
        "\n"
        "/quality_management - управление качеством 27.03.02\n"
        "\n"
        "/innovation - инноватика 27.03.05"
    )
    bot.send_message(message.chat.id, help_text)

@bot.message_handler(commands=['applied_computing'])
def applied_computing(message):
    markup = InlineKeyboardMarkup()
    markup.row_width = 2
    markup.add(
        InlineKeyboardButton("Прикл инф и прог", callback_data="prog"),
        InlineKeyboardButton("Интел инф системы и техн", callback_data="intel"),
    )
    bot.send_message(message.chat.id, "Направления по прикладной информатике", reply_markup=markup)

@bot.callback_query_handler(func=lambda call: True)
def query_handler(call):
    bot.answer_callback_query(callback_query_id=call.id)
    response_text = "Информация не найдена"
    if call.data == "prog":
        response_text = ("Информатика и программирование\nМатематика - 46 / Информационные технологии – 50\nРусский язык – 48\nИнформатика и ИКТ - 50, Физика - 42 / Техническая физика – 42\n")
    elif call.data == "intel":
        response_text = ("Интеллектуальные информационные системы и технологии\nМатематика - 46 / Информационные технологии – 50\nРусский язык – 48\nИнформатика и ИКТ - 50, Физика - 42 / Техническая физика – 42\n")

    bot.send_message(call.message.chat.id, response_text)

@bot.message_handler(commands=['_math_infa'])
def technosphere_safety(message):
    bot.send_message(message.chat.id, "Направление 01.03.02 — Прикладная математика и информатика\nМатематика - 39 / Информационные технологии – 50\nРусский язык – 40\nИнформатика и ИКТ - 50, Физика - 39 / Техническая физика – 39")

@bot.message_handler(commands=['applied_math_physics'])
def technosphere_safety(message):
    bot.send_message(message.chat.id, "Направление 03.03.01 — Прикладные математика и физика\nМатематика - 39 / Информационные технологии – 50\nРусский язык – 40\nИнформатика и ИКТ - 50, Физика - 39 / Техническая физика – 39")

@bot.message_handler(commands=['technosphere_safety'])
def technosphere_safety(message):
    bot.send_message(message.chat.id, "Направление 20.03.01 — Техносферная безопасность\nМатематика - 39 / Информационные технологии – 50\nРусский язык – 40\nИнформатика и ИКТ - 50, Физика - 39 / Техническая физика – 39")

@bot.message_handler(commands=['standardization'])
def standardization(message):
    bot.send_message(message.chat.id, "Направление 27.03.01 — Стандартизация и метрология\nМатематика - 39 / Информационные технологии – 50\nРусский язык – 40\nИнформатика и ИКТ - 50, Физика - 39 / Техническая физика – 39")

#@bot.message_handler(commands=['quality_management'])
#def quality_management(message):
 #   bot.send_message(message.chat.id, "Направление 27.03.02 — Управление качеством\nЦифровое качество и проектирование продукции\nМатематика - 39 / Информационные технологии – 50\nРусский язык – 40\nИнформатика и ИКТ - 50, Физика - 39 / Техническая физика – 39")

@bot.message_handler(commands=['innovation'])
def innovation(message):
    bot.send_message(message.chat.id, "Направление 27.03.05 — Инноватика\nМатематика - 39 / Информационные технологии – 50\nРусский язык – 40\nИнформатика и ИКТ - 50, Физика - 39 / Техническая физика - 39")

# Команда запуска диалога управления качеством
@bot.message_handler(commands=['quality_management'])
def send_quality_management(message):
    markup = InlineKeyboardMarkup()
    button_full_time = InlineKeyboardButton("Очная форма обучения", callback_data='full_time')
    button_part_time = InlineKeyboardButton("Заочная форма обучения", callback_data='part_time')
    markup.add(button_full_time, button_part_time)
    bot.send_message(message.chat.id, "Выберите форму обучения:", reply_markup=markup)

# Callback обработчик
@bot.callback_query_handler(func=lambda call: True)
def handle_query(call):
    if call.data == 'full_time':
        bot.send_message(call.message.chat.id, "Управление качеством в производственно-технологических системах, Цифровое качество и проектирование продукции")
    elif call.data == 'part_time':
        bot.send_message(call.message.chat.id, "Управление качеством в производственно-технологических системах, Цифровое качество и проектирование продукции")
    bot.answer_callback_query(call.id)

bot.polling(none_stop=True)


#@bot.message_handler(commands=['help'])
#def send_help(message):
    # Создаем клавиатуру
   # markup = ReplyKeyboardMarkup(resize_keyboard=True, one_time_keyboard=True)
    # Добавляем кнопки
   # markup.add('Посетите наш сайт', 'Посетите нашу группу в ВК')
    # Отправляем сообщение с этими кнопками
   # bot.send_message(message.chat.id, "Выберите опцию:", reply_markup=markup)

#@bot.message_handler(func=lambda message: True)
#def handle_message(message):
  #  if message.text == 'Посетите наш сайт':
   #     bot.send_message(message.chat.id, 'Посетите наш сайт: https://priem.guap.ru')
  #  elif message.text == 'Посетите нашу группу в ВК':
    #    bot.send_message(message.chat.id, 'Посетите нашу группу в ВК: https://vk.com/startuniversity')

#bot.polling(none_stop=True)

@bot.message_handler(commands=['chatsite'])
def send_help(message):
    # Создаем клавиатуру
    markup = ReplyKeyboardMarkup(resize_keyboard=True, one_time_keyboard=True)
    # Добавляем кнопки
    markup.add('Посетите наш сайт', 'Посетите нашу группу ВК', 'Чат поступающих после СПО', 'Чат поступающих после Школы ЕГЭ')
    # Отправляем сообщение с этими кнопками
    bot.send_message(message.chat.id, "Выберите опцию:", reply_markup=markup)

@bot.message_handler(func=lambda message: True)
def handle_message(message):
    if message.text == 'Посетите наш сайт':
        bot.send_message(message.chat.id, 'Посетите наш сайт: https://priem.guap.ru')
    elif message.text == 'Посетите нашу группу ВК':
        bot.send_message(message.chat.id, 'Посетите нашу группу в ВК: https://vk.com/startuniversity')
    elif message.text == 'Чат поступающих после СПО':
        bot.send_message(message.chat.id, 'Чат поступающих после СПО - https://t.me/+ewVO1bbJHl9hMjEy')
    elif message.text == 'Чат поступающих после Школы ЕГЭ':
        bot.send_message(message.chat.id,'Чат поступающих после Школы ЕГЭ - https://t.me/+O09226Ca0gIwNDhi')

bot.polling(none_stop=True)

while True:
    try:
        bot.polling(none_stop=True, interval=0, timeout=10)
    except Exception as e:
        print(f"Ошибка: {e}")
        # В реальных условиях использования желательно добавить задержку перед перезапуском
time.sleep(15)

@bot.message_handler(content_types=['photo'])
def handle_photo(message):
    # Ответ на фотографию
    bot.reply_to(message, 'Вы здесь очень хорошо получились!')

# Запуск бота
bot.polling(none_stop=True, interval=0, timeout=10)
