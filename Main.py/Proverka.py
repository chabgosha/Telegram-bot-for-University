Bot 3.0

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
def greet(message):
    bot.send_message(message.chat.id, f'Здравствуй, {message.from_user.first_name}! Воспользуйтесь командой / для получения списка доступных команд')


@bot.message_handler(commands=['priem'])
def site(message):
    help_text = (
        "Адрес:\n"
        "Санкт - Петербург, ул.Якубовича, д. 26\n"
        "\n"
        "Телефон:\n"
        "+7 (812)312 - 21 - 07\n"
        '\n'
        "Электронная почта:\n"
        "priem @ guap.run\n"
        "\n"
        "Режим работы:\n"
        "ПН–ПТ — с 10:00 до 18:00\n"
        "СБ–ВС — выходные дни\n"
        "\n"
        "Подать документы онлайн:\n"
        "https://enter.guap.ru/"
    )
    bot.send_message(message.chat.id, help_text)

@bot.message_handler(commands=['podacha'])
def site(message):
    help_text = (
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
        "/applied_math_physics - Информация о направлении Прикладные математика и физика\n" 
        "/applied_computing - Информация о направлении Прикладная информатика\n"
        "/technosphere_safety - Информация о направлении Техносферная безопасность\n"
        "/standardization - Информация о направлении Стандартизация и метрология\n"
        "/quality_management - Информация о направлении Управление качеством\n"
        "/innovation - Информация о направлении Инноватика\n"
    )
    bot.send_message(message.chat.id, help_text)

@bot.message_handler(commands=['applied_computing'])
def applied_computing(message):
    markup = InlineKeyboardMarkup()
    markup.row_width = 2
    markup.add(
        InlineKeyboardButton("Прикл инф и прог", callback_data="prog"),
        InlineKeyboardButton("Интел инф системы и техн", callback_data="intel"),
        InlineKeyboardButton("Прикл инф в инф сфере - КЦП", callback_data="info_kcp"),
        InlineKeyboardButton("Прикл инф в инф сфере - договоры", callback_data="info_contract")
    )
    bot.send_message(message.chat.id, "Выберите специализацию:", reply_markup=markup)

@bot.callback_query_handler(func=lambda call: True)
def query_handler(call):
    bot.answer_callback_query(callback_query_id=call.id)
    response_text = "Информация не найдена"
    if call.data == "prog":
        response_text = ("информатика и программирование\nМатематика - 46 / Информационные технологии – 50\nРусский язык – 48\nИнформатика и ИКТ - 50, Физика - 42 / Техническая физика – 42\n")
    elif call.data == "intel":
        response_text = ("Интеллектуальные информационные системы и технологии\nМатематика - 46 / Информационные технологии – 50\nРусский язык – 48\nИнформатика и ИКТ - 50, Физика - 42 / Техническая физика – 42\n")
    elif call.data == "info_kcp":
        response_text = ("Прикладная информатика в информационной  сфере - места в рамках КЦП\nМатематика - 60 / Информационные технологии – 60\nРусский язык – 54\nИнформатика и ИКТ - 60, Физика - 55 / Техническая физика – 55\n")
    elif call.data == "info_contract":
        response_text = ("Прикладная информатика в информационной сфере - места по договорам\nМатематика - 50 / Информационные технологии – 55\nРусский язык – 48\nИнформатика и ИКТ - 55, Физика - 45 / Техническая физика - 45\n")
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

@bot.message_handler(commands=['quality_management'])
def quality_management(message):
    bot.send_message(message.chat.id, "Направление 27.03.02 — Управление качеством\nЦифровое качество и проектирование продукции\nМатематика - 39 / Информационные технологии – 50\nРусский язык – 40\nИнформатика и ИКТ - 50, Физика - 39 / Техническая физика – 39")

@bot.message_handler(commands=['innovation'])
def innovation(message):
    bot.send_message(message.chat.id, "Направление 27.03.05 — Инноватика\nМатематика - 39 / Информационные технологии – 50\nРусский язык – 40\nИнформатика и ИКТ - 50, Физика - 39 / Техническая физика - 39")

@bot.message_handler(commands=['help'])
def send_help(message):
    # Создаем клавиатуру
    markup = ReplyKeyboardMarkup(resize_keyboard=True, one_time_keyboard=True)
    # Добавляем кнопки
    markup.add('Посетите наш сайт', 'Посетите нашу группу в ВК')
    # Отправляем сообщение с этими кнопками
    bot.send_message(message.chat.id, "Выберите опцию:", reply_markup=markup)

@bot.message_handler(func=lambda message: True)
def handle_message(message):
    if message.text == 'Посетите наш сайт':
        bot.send_message(message.chat.id, 'Посетите наш сайт: https://priem.guap.ru')
    elif message.text == 'Посетите нашу группу в ВК':
        bot.send_message(message.chat.id, 'Посетите нашу группу в ВК: https://vk.com/startuniversity')

bot.polling(none_stop=True)

@bot.message_handler(commands=['help'])
def send_help(message):
    # Создаем клавиатуру
    markup = ReplyKeyboardMarkup(resize_keyboard=True, one_time_keyboard=True)
    # Добавляем кнопки
    markup.add('Посетите наш сайт', 'Посетите нашу группу в ВК')
    # Отправляем сообщение с этими кнопками
    bot.send_message(message.chat.id, "Выберите опцию:", reply_markup=markup)

@bot.message_handler(func=lambda message: True)
def handle_message(message):
    if message.text == 'Посетите наш сайт':
        bot.send_message(message.chat.id, 'Посетите наш сайт: https://priem.guap.ru')
    elif message.text == 'Посетите нашу группу в ВК':
        bot.send_message(message.chat.id, 'Посетите нашу группу в ВК: https://vk.com/startuniversity')

bot.polling(none_stop=True)

@bot.message_handler(content_types=['photo'])
def handle_photo(message):
    # Ответ на фотографию
    bot.reply_to(message, 'Вы здесь очень хорошо получились!')

# Запуск бота
bot.polling(none_stop=True, interval=0)
