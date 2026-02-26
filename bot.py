import asyncio
from aiogram import Bot, Dispatcher
from aiogram.types import Message, ReplyKeyboardMarkup, KeyboardButton, FSInputFile
from aiogram.filters import Command

TOKEN = "8568764905:AAFa4sHPxd4UUTpnNE5mbDm-NIhLR4oGsf8"

bot = Bot(token=TOKEN)
dp = Dispatcher()

# ================== КЛАВИАТУРЫ ==================

main_keyboard = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="🟢 Получить рекомендацию")],
        [KeyboardButton(text="📚 Библиотека материалов")],
        [KeyboardButton(text="📢 Навигация по каналу")],
        [KeyboardButton(text="📅 Консультация")],
    ],
    resize_keyboard=True
)

library_keyboard = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="👶 Для родителей и детей")],
        [KeyboardButton(text="👤 Для взрослых")],
        [KeyboardButton(text="⬅️ В главное меню")]
    ],
    resize_keyboard=True
)

children_keyboard = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="📄 Материалы (PDF)")],
        [KeyboardButton(text="🎥 Вебинары")],
        [KeyboardButton(text="🟡 Курс «Я сама» — детский массаж")],
        [KeyboardButton(text="⬅️ В главное меню")]
    ],
    resize_keyboard=True
)


children_pdf_keyboard = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="📄 Вальгус и плоскостопие")],
        [KeyboardButton(text="📄 Сутулость у ребёнка")],
        [KeyboardButton(text="📄 Роль отца и здоровье дочери")],
        [KeyboardButton(text="⬅️ В главное меню")]
    ],
    resize_keyboard=True
)

children_webinars_keyboard = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="👟 Вся правда про обувь")],
        [KeyboardButton(text="🧍 Правильная осанка")],
        [KeyboardButton(text="🧠 Психосоматика и ортопедия")],
        [KeyboardButton(text="⬅️ В главное меню")]
    ],
    resize_keyboard=True
)

routes_keyboard = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="🟣 5-недельный цикл по ортопедии")],
        [KeyboardButton(text="⭐ Флагман «Спина–ноги» (глубокая система)")],
        [KeyboardButton(text="🔙 Вернуться")],
        [KeyboardButton(text="⬅️ В главное меню")]
    ],
    resize_keyboard=True
)



ortho_keyboard = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="🔍 Подойдёт ли мне этот формат?")],
        [KeyboardButton(text="▶️ Перейти к программе")],
        [KeyboardButton(text="🟢 Узнать о программе «Спина–ноги»")],  # ← НОВАЯ КНОПКА
        [KeyboardButton(text="📅 Консультация")],
        [KeyboardButton(text="⬅️ В главное меню")]
    ],
    resize_keyboard=True
)

spine_keyboard = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="🔍 Подойдёт ли мне формат «Спина–ноги»?")],
        [KeyboardButton(text="▶️ Перейти к программе «Спина–ноги»")],
        [KeyboardButton(text="📅 Консультация")],
        [KeyboardButton(text="🔙 Вернуться")],
        [KeyboardButton(text="⬅️ В главное меню")]
    ],
    resize_keyboard=True
)


adult_keyboard = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="📄 Головная боль")],
        [KeyboardButton(text="📄 Боль в пояснице")],
        [KeyboardButton(text="⬅️ В главное меню")]
    ],
    resize_keyboard=True
)

# ================== START ==================

@dp.message(Command("start"))
async def start(message: Message):
    await message.answer(
        "Здравствуйте.\n\n"
"Я бот «Я просто спросить» — помощник Анжелики Шестаковой.\n\n"

"Если вы здесь — значит, что-то в состоянии вас или вашего ребёнка вызывает вопросы.\n"
"Боль, осанка, стопы, поведение, усталость, перегруз —\n"
"или просто ощущение, что «что-то не так».\n\n"

"Моя задача — не поставить диагноз,\n"
"а помочь вам понять возможное направление и следующий шаг.\n\n"

"Здесь можно:\n"
"— получить структурированную рекомендацию\n"
"— изучить материалы\n"
"— найти нужную тему в канале\n"
"— записаться на консультацию\n\n"

"Выберите подходящий раздел ниже.",
        reply_markup=main_keyboard
    )


# ================== ВОЗВРАТ ==================

@dp.message(lambda m: m.text == "⬅️ В главное меню")
async def back_main(message: Message):
    await message.answer("Вы в главном меню.", reply_markup=main_keyboard)
@dp.message(lambda m: m.text == "🔙 Вернуться")
async def universal_back(message: Message):
    await message.answer(
        "К какому направлению вы хотите вернуться?",
        reply_markup=ReplyKeyboardMarkup(
            keyboard=[
                [KeyboardButton(text="👶 Форматы для ребёнка")],
                [KeyboardButton(text="👤 Форматы для взрослого")],
                [KeyboardButton(text="⬅️ В главное меню")]
            ],
            resize_keyboard=True
        )
    )


# ================== РЕКОМЕНДАЦИЯ ==================

recommend_start_keyboard = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="▶️ Начать")],
        [KeyboardButton(text="⬅️ В главное меню")]
    ],
    resize_keyboard=True
)

recommend_focus_keyboard = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="👶 О ребёнке")],
        [KeyboardButton(text="👤 О себе (взрослый)")],
        [KeyboardButton(text="⬅️ В главное меню")]
    ],
    resize_keyboard=True
)

recommend_child_keyboard = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="🦴 Движение, осанка, стопы")],
        [KeyboardButton(text="😟 Поведение, эмоции")],
        [KeyboardButton(text="🤷 Сложно сформулировать")],
        [KeyboardButton(text="⬅️ В главное меню")]
    ],
    resize_keyboard=True
)

@dp.message(lambda m: m.text == "🟢 Получить рекомендацию")
async def recommend_entry(message: Message):
    await message.answer(
        "Давайте спокойно разберёмся.\n\n"

        "Часто за одним симптомом скрывается\n"
        "более системный процесс.\n\n"

        "Я задам несколько коротких вопросов,\n"
        "чтобы помочь определить направление.\n\n"

        "Это не диагностика и не лечение —\n"
        "а ориентир, который поможет выбрать следующий шаг.\n\n"

        "Готовы начать?",
        reply_markup=recommend_start_keyboard
    )



@dp.message(lambda m: m.text == "▶️ Начать")
async def recommend_focus(message: Message):
    await message.answer(
        "Хорошо.\n\n"

        "Важно понять фокус.\n\n"

        "Сейчас больше беспокойства вызывает:\n"
        "— состояние ребёнка\n"
        "или\n"
        "— ваше собственное состояние?",
        reply_markup=recommend_focus_keyboard
    )



@dp.message(lambda m: m.text == "👶 О ребёнке")
async def recommend_child(message: Message):
    await message.answer(
    "Состояние ребёнка редко ограничивается\n"
    "одной конкретной проблемой.\n\n"

    "Часто осанка связана с дыханием,\n"
    "стопы — с общей стратегией движения,\n"
    "а поведение — с телесным напряжением.\n\n"

    "Что сейчас волнует вас больше всего?",
    reply_markup=recommend_child_keyboard
)


# ====== 5-НЕДЕЛЬНЫЙ ЦИКЛ ======

@dp.message(lambda m: m.text == "🦴 Движение, осанка, стопы")
async def child_ortho_intro(message: Message):
    await message.answer(
        "В таких вопросах часто начинают с упражнений и зарядок,\n"
        "направленных на визуальную проблему.\n"
        "Иногда это частично помогает.\n\n"
        "Но бывает, что результат недостаточный\n"
        "или его нет вовсе —\n"
        "не потому, что «делают неправильно»,\n"
        "а потому, что визуальная проблема\n"
        "в большинстве случаев — это цепочка\n"
        "взаимосвязанных состояний в организме.\n\n"
        "Именно поэтому так важно работать целостно\n"
        "с любой визуальной проблемой тела.\n"
        "Для ребёнка это особенно важно,\n"
        "поскольку организм находится в фазе роста.\n\n"
        "Для эффективной и безопасной работы\n"
        "я разработала 5-недельный цикл по ортопедии для детей.\n\n"
        "Программа работает адресно с проблемой,\n"
        "но в комплексном системном подходе.\n\n"
        "Цикл направлен на работу со следующими состояниями:\n"
        "— нарушение зрения\n"
        "— сутулость и напряжение / боль в шее\n"
        "— гиперлордоз\n"
        "— плоскостопие / вальгус\n"
        "— аденоиды и иммунитет\n\n"
        "Узнать подробности о программе\n"
        "и присоединиться к ней\n"
        "вы можете ниже в меню.\n\n"
        "Если необходима персональная стратегия\n"
        "и более точное понимание пути для вашего ребёнка —\n"
        "вы можете записаться на консультацию.",
        reply_markup=routes_keyboard
    )


@dp.message(lambda m: m.text == "🟣 5-недельный цикл по ортопедии")
async def ortho_program(message: Message):
    await message.answer(
        "Программа работает комплексно с:\n"
        "— зрением\n"
        "— сутулостью и шеей\n"
        "— гиперлордозом\n"
        "— плоскостопием / вальгусом\n"
        "— иммунитетом\n\n"
"\n\n"
"Если вы понимаете, что ситуация глубже,\n"
"или хотите устойчивых изменений на годы вперёд —\n"
"обратите внимание на флагманскую программу «Спина–ноги».\n\n"

        "Подробнее:\n https://senseschool.online/",
        reply_markup=ortho_keyboard
    )
@dp.message(lambda m: m.text == "🟢 Узнать о программе «Спина–ноги»")
async def go_to_spine_from_ortho(message: Message):
    await spine_route(message)

@dp.message(lambda m: m.text == "🔍 Подойдёт ли мне этот формат?")
async def ortho_fit(message: Message):
    await message.answer(
        "Вся программа «5-ти недельного цикла по ортопедии для детей» "
        "разработана так, чтобы ребёнок получал разнообразную и оптимальную нагрузку.\n\n"

        "Программа подходит, если:\n"
        "— у ребёнка есть проблемы со зрением,\n"
        "— есть сутулость и «сядь ровно» не помогает,\n"
        "— ребёнок не готов к длительным занятиям,\n"
        "— вы хотите короткие и грамотные техники,\n"
        "— ребёнок много сидит или сутулится,\n"
        "— есть «компьютерная» шея или напряжение,\n"
        "— наблюдается гиперлордоз или слабость спины,\n"
        "— есть плоскостопие / вальгус,\n"
        "— ребёнок часто болеет или есть аденоиды.\n\n"

        "Если вы чувствуете, что ситуация глубже "
        "или уже пробовали разные форматы —\n"
        "возможно, вам подойдёт более расширенный маршрут «Спина–ноги».",
        reply_markup=ReplyKeyboardMarkup(
            keyboard=[
                [KeyboardButton(text="🟢 Перейти к «Спина–ноги»")],
                [KeyboardButton(text="▶️ Перейти к программе")],
                [KeyboardButton(text="📅 Консультация")],
                [KeyboardButton(text="⬅️ В главное меню")]
            ],
            resize_keyboard=True
        )
    )
@dp.message(lambda m: m.text == "🟢 Перейти к «Спина–ноги»")
async def go_to_spine_route(message: Message):
    await spine_route(message)




@dp.message(lambda m: m.text == "▶️ Перейти к программе")
async def ortho_link(message: Message):
    await message.answer(
        "Подробности о 5-недельном цикле по ортопедии для детей:\n"
        "https://senseschool.online/\n\n"
        "Если формат откликается — можно начать в комфортном темпе.\n"
        "Если есть сомнения — консультация поможет определить стратегию.",
        reply_markup=ReplyKeyboardMarkup(
            keyboard=[
                [KeyboardButton(text="🔙 Вернуться")],
                [KeyboardButton(text="📅 Консультация")],
                [KeyboardButton(text="⬅️ В главное меню")]
            ],
            resize_keyboard=True
        )
    )


# ====== СПИНА–НОГИ (УГЛУБЛЁННЫЙ) ======

@dp.message(lambda m: m.text == "⭐ Флагман «Спина–ноги» (глубокая система)")
async def spine_route(message: Message):
    await message.answer(
        "«Спина–ноги» — это флагманский маршрут системной работы.\n\n"

"Это не просто программа упражнений\n"
"и не только коррекция осанки.\n\n"

"Это глубокая перестройка двигательных стратегий ребёнка,\n"
"работа с причинами нарушений\n"
"и активное участие родителя в процессе.\n\n"

"Если 5-недельный цикл — это комплексная коррекция,\n"
"то «Спина–ноги» — это системная трансформация движения.\n\n"

"Здесь мы работаем шире:\n"
"— как ребёнок двигается\n"
"— как он адаптируется к нагрузке\n"
"— какие компенсаторные схемы уже сформированы\n"
"— как среда влияет на его тело\n\n"

"Подходит тем, кто хочет устойчивых изменений,\n"
"а не временного улучшения.\n\n"

"Это более глубокий и включённый формат работы.\n\n"

"Это программа для родителей,\n"
"которые готовы мыслить системно\n"
"и хотят видеть результат не на месяц,\n"
"а на годы вперёд.\n\n"
"Если вам важно не просто «исправить осанку»,\n"
"а изменить стратегию развития ребёнка —\n"
"этот формат для вас.",

        reply_markup=spine_keyboard
    )
@dp.message(lambda m: m.text == "🔍 Подойдёт ли мне формат «Спина–ноги»?")
async def spine_fit(message: Message):
    await message.answer(
        "Формат «Спина–ноги» подойдёт, если:\n\n"
"— вы уже пробовали упражнения, но результат нестабильный;\n"
"— проблема возвращается;\n"
"— есть сочетание нескольких состояний (осанка + стопы + шея);\n"
"— вы хотите понимать причины, а не просто выполнять технику;\n"
"— важно выстроить стратегию развития ребёнка.\n\n"

"Если вы чувствуете, что ситуация глубже,\n"
"и хочется системности — этот маршрут для вас.\n\n"

"Если остаются сомнения,\n"
"самым точным шагом будет консультация,\n"
"где вы получите индивидуальную стратегию.",
        reply_markup=spine_keyboard
    )
@dp.message(lambda m: m.text == "▶️ Перейти к программе «Спина–ноги»")
async def spine_link(message: Message):
    await message.answer(
        "Подробности о программе «Спина–ноги»:\n"
        "https://senseschool.online/\n\n"
        "Если остались вопросы — консультация поможет определить, "
        "подходит ли формат именно вашему ребёнку.",
        reply_markup=spine_keyboard
    )






# ===== ПОВЕДЕНИЕ / ЭМОЦИИ =====

behavior_keyboard = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="🟣 Практикум «Открытые грани воспитания»")],
        [KeyboardButton(text="🟢 Практикум «Воспитание мальчиков и девочек»")],
        [KeyboardButton(text="🔵 4-недельная программа по воспитанию")],
        [KeyboardButton(text="📅 Консультация")],
        [KeyboardButton(text="⬅️ В главное меню")]
    ],
    resize_keyboard=True
)

@dp.message(lambda m: m.text == "😟 Поведение, эмоции")
async def recommend_child_behavior(message: Message):
    await message.answer(
        "Поведение ребёнка редко бывает «просто характером».\n\n"

"Агрессия, истерики, замкнутость,\n"
"отсутствие контакта или «он меня не слышит» —\n"
"часто это сигнал.\n\n"

"Поведение ребёнка связано:\n"
"— с его телесным состоянием\n"
"— с уровнем напряжения\n"
"— с отношениями в семье\n"
"— с эмоциональной атмосферой\n\n"

"Очень часто то, что выглядит как проблема поведения,\n"
"на самом деле является реакцией системы.\n\n"

"Чтобы разобраться глубже,\n"
"выберите подходящий формат:",
        reply_markup=behavior_keyboard
    )


# --- ОТКРЫТЫЕ ГРАНИ ---

@dp.message(lambda m: m.text == "🟣 Практикум «Открытые грани воспитания»")
async def open_grani(message: Message):
    await message.answer(
        "Практикум помогает глубже понять реакции ребёнка\n"
        "и выстроить более спокойную стратегию взаимодействия.\n\n"
        "Подробности:\nhttps://senseschool.online/\n\n"
        "Можно начать самостоятельно или обсудить формат на консультации.",
        reply_markup=ReplyKeyboardMarkup(
            keyboard=[
                [KeyboardButton(text="🔙 Вернуться")],
                [KeyboardButton(text="📅 Консультация")],
                [KeyboardButton(text="⬅️ В главное меню")]
            ],
            resize_keyboard=True
        )
    )


# --- ВОСПИТАНИЕ МАЛЬЧИКОВ И ДЕВОЧЕК ---

@dp.message(lambda m: m.text == "🟢 Практикум «Воспитание мальчиков и девочек»")
async def boys_girls(message: Message):
    await message.answer(
        "Программа о ролях родителей,\n"
        "особенностях воспитания мальчиков и девочек\n"
        "и причинах повторяющихся конфликтов.\n\n"
        "Подробности:\nhttps://senseschool.online/\n\n"
        "Если формат вызывает вопросы — консультация поможет определить следующий шаг.",
        reply_markup=ReplyKeyboardMarkup(
            keyboard=[
                [KeyboardButton(text="🔙 Вернуться")],
                [KeyboardButton(text="📅 Консультация")],
                [KeyboardButton(text="⬅️ В главное меню")]
            ],
            resize_keyboard=True
        )
    )


# --- 4 НЕДЕЛИ ---

@dp.message(lambda m: m.text == "🔵 4-недельная программа по воспитанию")
async def program_4weeks(message: Message):
    await message.answer(
        "Системная 4-недельная работа\n"
        "по выстраиванию здоровой коммуникации с ребёнком.\n\n"
        "Подробности:\nhttps://senseschool.online/\n\n"
        "Формат подходит тем, кто готов работать глубже и последовательно.",
        reply_markup=ReplyKeyboardMarkup(
            keyboard=[
                [KeyboardButton(text="🔙 Вернуться")],
                [KeyboardButton(text="📅 Консультация")],
                [KeyboardButton(text="⬅️ В главное меню")]
            ],
            resize_keyboard=True
        )
    )


@dp.message(lambda m: m.text == "🤷 Сложно сформулировать")
async def recommend_child_unclear(message: Message):
    await message.answer(
    "Это нормально — не понимать сразу, с чего начать.\n\n"

    "Когда сложно описать состояние ребёнка,\n"
    "чаще всего проблема носит системный характер.\n\n"

    "В таких случаях самый точный и безопасный шаг —\n"
    "индивидуальная консультация.\n\n"

    "На консультации мы:\n"
    "— определяем первопричины\n"
    "— выстраиваем стратегию работы\n"
    "— исключаем лишние действия\n\n"

    "Это экономит время, силы и снижает риск ошибок.",
    reply_markup=ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="📅 Перейти к консультации")],
            [KeyboardButton(text="⬅️ В главное меню")]
        ],
        resize_keyboard=True
    )
)

@dp.message(lambda m: m.text == "📅 Перейти к консультации")
async def go_to_consult(message: Message):
    await consult(message)


# ===== ВЗРОСЛЫЙ: УТОЧНЕНИЕ =====

recommend_adult_focus_keyboard = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="🤕 Боль / напряжение в теле")],
        [KeyboardButton(text="😮‍💨 Усталость / перегруз")],
        [KeyboardButton(text="🤷 Сложно описать")],
        [KeyboardButton(text="⬅️ В главное меню")]
    ],
    resize_keyboard=True
)

@dp.message(lambda m: m.text == "👤 О себе (взрослый)")
async def recommend_adult(message: Message):
    await message.answer(
    "Состояние взрослого редко сводится\n"
    "к одному симптому.\n\n"

    "Боль в спине может быть связана\n"
    "с дыханием и уровнем стресса.\n"
    "Усталость — с внутренним напряжением.\n"
    "Головные боли — с перегрузом системы.\n\n"

    "Что сейчас ощущается наиболее выражено?",
    reply_markup=recommend_adult_focus_keyboard
)



# ===== ВЗРОСЛЫЕ ПРОГРАММЫ =====

adult_pain_keyboard = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="🟣 Жизнь без боли и грыж")],
        [KeyboardButton(text="🟢 Головные боли и боли в шее")],
        [KeyboardButton(text="📅 Консультация")],
        [KeyboardButton(text="🔙 Вернуться")],
        [KeyboardButton(text="⬅️ В главное меню")]
    ],
    resize_keyboard=True
)



adult_resource_keyboard = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="🔵 Включи ресурс")],
        [KeyboardButton(text="🟡 Свободное тело")],
        [KeyboardButton(text="🧘 Медитации")],
        [KeyboardButton(text="📅 Консультация")],
        [KeyboardButton(text="⬅️ В главное меню")]
    ],
    resize_keyboard=True
)

adult_identity_keyboard = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="🟠 Уметь слышать себя")],
        [KeyboardButton(text="📅 Консультация")],
        [KeyboardButton(text="⬅️ В главное меню")]
    ],
    resize_keyboard=True
)

@dp.message(lambda m: m.text == "🤕 Боль / напряжение в теле")
async def adult_pain(message: Message):
    await message.answer(
        "Тело никогда не «болит просто так».\n\n"
        "Когда боль повторяется или сохраняется долго,\n"
        "важно работать не только с симптомом,\n"
        "а с системой целиком.\n\n"
        "Выберите формат:",
        reply_markup=adult_pain_keyboard
    )


@dp.message(lambda m: m.text == "😮‍💨 Усталость / перегруз")
async def adult_fatigue(message: Message):
    await message.answer(
        "Усталость — это не всегда про отдых.\n"
        "Иногда это про отсутствие контакта с собой.\n\n"
        "Выберите формат:",
        reply_markup=adult_resource_keyboard
    )


@dp.message(lambda m: m.text == "🤷 Сложно описать")
async def adult_unclear(message: Message):
    await message.answer(
    "Если состояние сложно сформулировать,\n"
    "часто это признак системного перегруза.\n\n"

    "Когда нет чёткого понимания причины,\n"
    "лучше не действовать наугад.\n\n"

    "Консультация помогает:\n"
    "— увидеть картину целиком\n"
    "— определить ключевой механизм\n"
    "— выбрать оптимальный формат работы\n\n"

    "Это точка ясности.",
    reply_markup=ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="📅 Перейти к консультации")],
            [KeyboardButton(text="⬅️ В главное меню")]
        ],
        resize_keyboard=True
    )
)

# --- ЖИЗНЬ БЕЗ БОЛИ ---

@dp.message(lambda m: m.text == "🟣 Жизнь без боли и грыж")
async def life_without_pain(message: Message):
    await message.answer(
        "Программа о системной работе с позвоночником\n"
        "и причинах повторяющихся болей.\n\n"
        "Подробнее:\nhttps://senseschool.online/\n\n"
        "Подходит тем, кто хочет устойчивого результата.",
        reply_markup=ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="🔙 Вернуться")],
        [KeyboardButton(text="📅 Консультация")],
        [KeyboardButton(text="⬅️ В главное меню")]
    ],
    resize_keyboard=True
)
)

# --- ГОЛОВНЫЕ БОЛИ ---

@dp.message(lambda m: m.text == "🟢 Головные боли и боли в шее")
async def headaches_program(message: Message):
    await message.answer(
        "Программа о связи дыхания, мышечных спазмов\n"
        "и сосудистой работы.\n\n"
        "Подробнее:\nhttps://senseschool.online/\n\n"
        "Подходит при повторяющихся головных болях.",
        reply_markup=ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="🔙 Вернуться")],
        [KeyboardButton(text="📅 Консультация")],
        [KeyboardButton(text="⬅️ В главное меню")]
    ],
    resize_keyboard=True
)
)

    


# --- ВКЛЮЧИ РЕСУРС ---

@dp.message(lambda m: m.text == "🔵 Включи ресурс")
async def enable_resource(message: Message):
    await message.answer(
        "Формат для восстановления энергии\n"
        "и выхода из состояния перегруза.\n\n"
        "Подробнее:\nhttps://senseschool.online/",
        reply_markup=ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="🔙 Вернуться")],
        [KeyboardButton(text="📅 Консультация")],
        [KeyboardButton(text="⬅️ В главное меню")]
    ],
    resize_keyboard=True
)
)
    

# --- СВОБОДНОЕ ТЕЛО ---

@dp.message(lambda m: m.text == "🟡 Свободное тело")
async def free_body(message: Message):
    await message.answer(
        "Программа по восстановлению движения,\n"
        "дыхания и контакта с телом.\n\n"
        "Подробнее:\nhttps://senseschool.online/",
        reply_markup=ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="🔙 Вернуться")],
        [KeyboardButton(text="📅 Консультация")],
        [KeyboardButton(text="⬅️ В главное меню")]
    ],
    resize_keyboard=True
)
)    


# --- МЕДИТАЦИИ ---

@dp.message(lambda m: m.text == "🧘 Медитации")
async def meditations(message: Message):
    await message.answer(
        "Медитации для восстановления внутреннего равновесия.\n\n"
        "Подробнее:\nhttps://senseschool.online/",
        reply_markup=ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="🔙 Вернуться")],
        [KeyboardButton(text="📅 Консультация")],
        [KeyboardButton(text="⬅️ В главное меню")]
    ],
    resize_keyboard=True
)
)


# --- УМЕТЬ СЛЫШАТЬ СЕБЯ ---

@dp.message(lambda m: m.text == "🟠 Уметь слышать себя")
async def hear_yourself(message: Message):
    await message.answer(
        "Программа о возвращении к себе\n"
        "и восстановлении внутренней опоры.\n\n"
        "Подробнее:\nhttps://senseschool.online/",
        reply_markup=ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="🔙 Вернуться")],
        [KeyboardButton(text="📅 Консультация")],
        [KeyboardButton(text="⬅️ В главное меню")]
    ],
    resize_keyboard=True
)
)
# ===== ВОЗВРАТ ВЗРОСЛОЙ ВЕТКИ =====

@dp.message(lambda m: m.text == "👶 Форматы для ребёнка")
async def back_child_formats(message: Message):
    await message.answer(
        "Что в состоянии ребёнка волнует больше всего?",
        reply_markup=recommend_child_keyboard
    )

@dp.message(lambda m: m.text == "👤 Форматы для взрослого")
async def back_adult_formats(message: Message):
    await message.answer(
        "Что сейчас ощущается сложнее всего?",
        reply_markup=recommend_adult_focus_keyboard
    )


@dp.message(lambda m: m.text == "🔄 Сменить направление")
async def adult_change_direction(message: Message):
    await message.answer(
        "Что сейчас ощущается сложнее всего?",
        reply_markup=recommend_adult_focus_keyboard
    )


# ================== БИБЛИОТЕКА ==================

@dp.message(lambda m: m.text == "📚 Библиотека материалов")
async def library(message: Message):
    await message.answer(
    "Библиотека — это структурированные материалы,\n"
    "которые помогут глубже понять процессы в теле\n"
    "и увидеть взаимосвязи.\n\n"

    "Здесь вы найдёте:\n"
    "— практические PDF-гайды\n"
    "— вебинары\n"
    "— разборы типичных состояний\n\n"

    "Выберите раздел:",
    reply_markup=library_keyboard
)

@dp.message(lambda m: m.text == "🟡 Курс «Я сама» — детский массаж")
async def ya_sama(message: Message):
    await message.answer(
        "«Я сама» — это онлайн-курс по детскому массажу в записи.\n\n"

        "Он создан для родителей, которые хотят:\n"
        "— понимать действия массажиста;\n"
        "— контролировать качество работы;\n"
        "— безопасно выполнять базовые техники самостоятельно;\n"
        "— видеть тревожные сигналы и понимать, когда нужен специалист.\n\n"

        "Это не замена врачу.\n"
        "Это инструмент осознанного родителя.\n\n"

        "Курс доступен в записи и проходит в удобном для вас темпе.\n\n"
        "Подробнее:\nhttps://senseschool.online/",
        reply_markup=children_keyboard
    )

@dp.message(lambda m: m.text == "👶 Для родителей и детей")
async def library_children(message: Message):
    await message.answer(
    "Материалы по развитию ребёнка,\n"
    "ортопедии, поведению и формированию тела.\n\n"

    "Это не просто упражнения,\n"
    "а объяснение причин и стратегий.\n\n"

    "Выберите формат:",
    reply_markup=children_keyboard
)


@dp.message(lambda m: m.text == "📄 Материалы (PDF)")
async def children_pdfs(message: Message):
    await message.answer("Выберите материал:", reply_markup=children_pdf_keyboard)

@dp.message(lambda m: m.text == "🎥 Вебинары")
async def children_webinars(message: Message):
    await message.answer("Выберите вебинар:", reply_markup=children_webinars_keyboard)

@dp.message(lambda m: m.text == "👤 Для взрослых")
async def library_adult(message: Message):
    await message.answer(
    "Материалы для взрослых о теле,\n"
    "напряжении, боли и восстановлении ресурса.\n\n"

    "Выберите материал:",
    reply_markup=adult_keyboard
)


# ================== PDF ==================

@dp.message(lambda m: m.text == "📄 Вальгус и плоскостопие")
async def valgus(message: Message):
    await message.answer_document(FSInputFile("valgus.pdf"))

@dp.message(lambda m: m.text == "📄 Сутулость у ребёнка")
async def posture(message: Message):
    await message.answer_document(FSInputFile("posture_child.pdf"))

@dp.message(lambda m: m.text == "📄 Роль отца и здоровье дочери")
async def father(message: Message):
    await message.answer_document(FSInputFile("father_daughter.pdf"))

@dp.message(lambda m: m.text == "📄 Головная боль")
async def headache(message: Message):
    await message.answer_document(FSInputFile("headache.pdf"))

@dp.message(lambda m: m.text == "📄 Боль в пояснице")
async def back(message: Message):
    await message.answer_document(FSInputFile("lower_back.pdf"))

# ================== ВЕБИНАРЫ ==================

@dp.message(lambda m: m.text == "👟 Вся правда про обувь")
async def shoes(message: Message):
    await message.answer("Вебинар размещён на платформе GetCourse.")

@dp.message(lambda m: m.text == "🧍 Правильная осанка")
async def posture_webinar(message: Message):
    await message.answer("Вебинар размещён на платформе GetCourse.")

@dp.message(lambda m: m.text == "🧠 Психосоматика и ортопедия")
async def psycho(message: Message):
    await message.answer("Вебинар размещён на платформе GetCourse.")

# ================== КОНСУЛЬТАЦИЯ ==================

@dp.message(lambda m: m.text == "📅 Консультация")
async def consult(message: Message):
    await message.answer(
        "Консультация — это не просто встреча.\n\n"
        "Это формат, в котором мы:\n"
        "— разбираем первопричины состояния\n"
        "— определяем реальные механизмы проблемы\n"
        "— выстраиваем персональную стратегию восстановления\n\n"

        "Консультация особенно актуальна, если:\n"
        "— ситуация повторяется\n"
        "— пробовали разные форматы, но результат нестабильный\n"
        "— есть сочетание нескольких состояний\n"
        "— вы хотите чёткий план действий\n\n"

        "Форматы проведения:\n"
        "— онлайн\n"
        "— очно (Санкт-Петербург)\n\n"

        "Для кого:\n"
        "— дети до года\n"
        "— дети старше года\n"
        "— взрослые\n\n"

        "Записаться можно по ссылке:\n"
        "https://senseschool.online/onlineconsultaciya",
        reply_markup=main_keyboard
    )


# ================== НАВИГАЦИЯ ПО КАНАЛУ ==================

@dp.message(lambda m: m.text == "📢 Навигация по каналу")
async def channel_navigation(message: Message):
    await message.answer(
        "В Telegram-канале Анжелики собрана большая база знаний:\n\n"

        "— ортопедия и развитие детей\n"
        "— разборы диагнозов\n"
        "— поведение и эмоциональные состояния\n"
        "— практические рекомендации\n"
        "— бесплатные программы\n\n"

        "Вся информация структурирована по тегам.\n"
        "Вы можете быстро найти тему, которая актуальна именно для вас.\n\n"

        "Полная навигация по каналу:\n"
        "https://t.me/shestakova_anzhelika/2070\n\n"

        "Если вы ещё не подписаны — рекомендую подписаться, "
        "чтобы не пропускать новые материалы.",
        reply_markup=main_keyboard
    )


# ================== RUN ==================

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
