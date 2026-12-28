import asyncio
import os
import random
from aiohttp import web
from aiogram import Bot, Dispatcher, F
from aiogram.types import Message, CallbackQuery, FSInputFile
from aiogram.utils.keyboard import InlineKeyboardBuilder

dp = Dispatcher()

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
IMG_DIR = os.path.join(BASE_DIR, "images")

# --- ПЕРСОНАЖИ ---
CHARACTERS = {
    "buster": {
        "name": "Buster",
        "profile": [2, 1, 2, 1, 1],
        "image": "char_buster.jpg",
        "bio": "Стример, который орёт «дабалью!» на весь чат и угарает так, что уши вянут. Человек-мем, который всегда в кадре и всегда что-то мутит. Дабалью, бля!"
    },
    "oldgod": {
        "name": "Старый Бог",
        "profile": [3, 2, 2, 1, 1],
        "image": "char_oldgod.jpg",
        "bio": "Стример, который видел всё и ещё немного. Говорит на своём языке, шутит так, что не всегда понятно, и живёт в своём мире. Легенда."
    },
    "mellstroy": {
        "name": "Mellstroy",
        "profile": [1, 2, 2, 1, 2],
        "image": "char_mellstroy.jpg",
        "bio": "Король муток и скандалов. Деньги, тусы, крики. Хочет всё и сразу, плевать на правила. Опасно, но весело."
    },
    "strogo": {
        "name": "StRoGo",
        "profile": [2, 2, 3, 2, 3],
        "image": "char_strogo.jpg",
        "bio": "Стример с лицом булочки и сердцем деда. Угарает, но и грустит. Говорит много, делает мало, но зато честно."
    },
    "papich": {
        "name": "Papich",
        "profile": [2, 3, 3, 3, 3],
        "image": "char_papich.jpg",
        "bio": "Человек-мем. Сарказм, понты и немного хаоса. Любит быть в центре внимания и выглядеть сложнее, чем есть."
    },
}

# --- ОБЩИЕ ВОПРОСЫ ---
QUESTIONS = [
    {"text": "1. Насколько ты жир ебаный?", "options": ["Оу да я жирнич", "Мама говорит я нормальный", "Когда ветер, ношу гири в рюкзаке"], "images": ["q1_1.jpg", "q1_2.jpg", "q1_3.jpg"]},
    {"text": "2. Чё по росту?", "options": ["Голова болит, потому что бьюсь ей об луну", "В дверной проём влазию", "Хожу пешком под стол"], "images": ["q2_1.jpg", "q2_2.jpg", "q2_3.jpg"]},
    {"text": "3. Какую волосню предпочитаешь?", "options": ["Длинные как хвост лошади", "Лобковый дрипчик", "Хвостики кошкодевочки"], "images": ["q3_1.jpg", "q3_2.jpg", "q3_3.jpg"]},
    {"text": "4. Что требуешь от своей четвертинки?", "options": ["Money ну или хотя бы monkey", "Готовить как мама (почти недостижимо)", "Лошидиный хуу... УМ"], "images": ["q4_1.jpg", "q4_2.jpg", "q4_3.jpg"]},
    {"text": "5. Как ты относишься к ЗППП?", "options": ["Кайф", "Имеется", "Нет (наверное)"], "images": ["q5_1.jpg", "q5_2.jpg", "q5_3.jpg"]},
]

# --- ВОПРОСЫ СТАРОГО БОГА ---
QUESTIONS_OLDGOD = [
    {"text": "1. Насколько ты жир ебаный?", "options": ["Оу да я жирнич", "Мама говорит я нормальный", "Когда ветер, ношу гири в рюкзаке"], "images": ["oldgod_q1_3.jpg", "oldgod_q1_2.jpg", "oldgod_q1_1.jpg"]},
    {"text": "2. Чё по росту?", "options": ["Голова болит, потому что бьюсь ей об луну", "В дверной проём влазию", "Хожу пешком под стол"], "images": ["q2_1.jpg", "q2_2.jpg", "q2_3.jpg"]},
    {"text": "3. Какую волосню предпочитаешь?", "options": ["Длинные как хвост лошади", "Лобковый дрипчик", "Хвостики кошкодевочки"], "images": ["oldgod_q3_1.jpg", "oldgod_q3_2.jpg", "oldgod_q3_3.jpg"]},
    {"text": "4. Что требуешь от своей четвертинки?", "options": ["Money ну или хотя бы monkey", "Готовить как мама (почти недостижимо)", "Лошидиный хуу... УМ"], "images": ["q4_1.jpg", "q4_2.jpg", "q4_3.jpg"]},
    {"text": "5. Как ты относишься к ЗППП?", "options": ["Кайф", "Имеется", "Нет (наверное)"], "images": ["oldgod_q5_1.jpg", "oldgod_q5_2.jpg", "oldgod_q5_3.jpg"]},
]

# --- ВОПРОСЫ БУСТЕРА ---
QUESTIONS_BUSTER = [
    {"text": "1. В чем ты шаришь?", "options": ["Киберспорт", "Жиронабор", "Сосании хуев"], "images": ["buster_q1_1.jpg", "buster_q1_2.jpg", "buster_q1_3.jpg"]},
    {"text": "2. Чё по росту?", "options": ["Голова болит, потому что бьюсь ей об луну", "В дверной проём влазию", "Хожу пешком под стол"], "images": ["q2_1.jpg", "q2_2.jpg", "q2_3.jpg"]},
    {"text": "3. Какую волосню предпочитаешь?", "options": ["Длинные как хвост лошади", "Лобковый дрипчик", "Хвостики кошкодевочки"], "images": ["q3_1.jpg", "q3_2.jpg", "q3_3.jpg"]},
    {"text": "4. Какую клаву предпочитаешь?", "options": ["Магнитная", "Механическая", "Кока"], "images": ["buster_q4_1.jpg", "buster_q4_2.jpg", "buster_q4_3.jpg"]},
    {"text": "5. Как ты относишься к ЗППП?", "options": ["Кайф", "Имеется", "Нет (наверное)"], "images": ["buster_q5_1.jpg", "q5_2.jpg", "q5_3.jpg"]},
]

# --- ВОПРОСЫ МЕЛСТРОЯ ---
QUESTIONS_MELLSTROY = [
    {"text": "1. Насколько ты жир ебаный?", "options": ["Оу да я жирнич", "Мама говорит я нормальный", "Когда ветер, ношу гири в рюкзаке"], "images": ["q1_1.jpg", "q1_2.jpg", "q1_3.jpg"]},
    {"text": "2. Чё по росту?", "options": ["Голова болит, потому что бьюсь ей об луну", "В дверной проём влазию", "Хожу пешком под стол"], "images": ["mellstroy_q2_1.jpg", "mellstroy_q2_2.jpg", "mellstroy_q2_3.jpg"]},
    {"text": "3. Какую волосню предпочитаешь?", "options": ["Длинные как хвост лошади", "Рваный пац", "Мечтаю отомстить брату"], "images": ["mellstroy_q3_1.jpg", "mellstroy_q3_2.jpg", "mellstroy_q3_3.jpg"]},
    {"text": "4. Что требуешь от своей четвертинки?", "options": ["Умение сосать хуй", "Готовить как мама (почти недостижимо)", "Лошидиный хуу... УМ"], "images": ["mellstroy_q4_1.jpg", "mellstroy_q4_2.jpg", "mellstroy_q4_3.jpg"]},
    {"text": "5. Как ты относишься к ЗППП?", "options": ["Кайф", "Имеется", "Нет (наверное)"], "images": ["mellstroy_q5_1.jpg", "q5_2.jpg", "q5_3.jpg"]},
]

# --- ВОПРОСЫ ПАПИЧА ---
QUESTIONS_PAPICH = [
    {"text": "1. Насколько ты жир ебаный?", "options": ["Оу да я жирнич", "Мама говорит я нормальный", "Когда ветер, ношу гири в рюкзаке"], "images": ["papich_q1_1.jpg", "papich_q1_2.jpg", "papich_q1_3.jpg"]},
    {"text": "2. Ваша стрессоустойчивость?", "options": ["Нормально, расслабляемся", "Разрабы дауны", "Мне этот мир абсолютно понятен"], "images": ["papich_q2_1.jpg", "papich_q2_2.jpg", "papich_q2_3.jpg"]},
    {"text": "3. -", "options": ["Неправильно", "Неправильно", "Неправильно"], "images": ["papich_q3_1.jpg", "papich_q3_2.jpg", "papich_q3_3.jpg"]},
    {"text": "4. Как относишься к играм)?", "options": ["Люблю сюжетные игры", "Люблю жесткое с разговорами", "1VSмладенец"], "images": ["papich_q4_1.jpg", "papich_q4_2.jpg", "papich_q4_3.jpg"]},
    {"text": "5. Как ты относишься к ЗППП?", "options": ["Кайф", "Имеется", "Нет (наверное)"], "images": ["papich_q5_1.jpg", "q5_2.jpg", "q5_3.jpg"]},
]

user_data = {}


def get_questions(char_key):
    if char_key == "oldgod":
        return QUESTIONS_OLDGOD
    if char_key == "buster":
        return QUESTIONS_BUSTER
    if char_key == "mellstroy":
        return QUESTIONS_MELLSTROY
    if char_key == "papich":
        return QUESTIONS_PAPICH
    return QUESTIONS


def get_title_path():
    for ext in ("jpg", "jpeg", "png", "webp"):
        path = os.path.join(IMG_DIR, f"title.{ext}")
        if os.path.exists(path):
            return path
    return None


async def delete_msg(bot, chat_id, msg_id):
    try:
        await bot.delete_message(chat_id=chat_id, message_id=msg_id)
    except Exception:
        pass


async def clear_state(bot, state):
    for mid in state.get("active_messages", []):
        await delete_msg(bot, state["chat_id"], mid)
    state["active_messages"] = []


def reset_state(chat_id):
    return {
        "character": None,
        "answers": [],
        "question_index": 0,
        "active_messages": [],
        "chat_id": chat_id,
    }


async def send_home(bot, state):
    builder = InlineKeyboardBuilder()
    builder.button(text="🔥 Погнали", callback_data="open_chars")

    caption = (
        "💀 ЧЕК НА ЕБАНУТОСТЬ 💀\n\n"
        "🧠 Этот бот для тех, кто хочет узнать, насколько он совместим со своим объектом мастурбации.\n\n"
        "😎 Тут ты узнаешь, насколько ты совместим со своим кумиром, куском мяса или легендой.\n\n"
        "📝 5 вопросов. Честные ответы. Никаких соплей.\n\n"
        "🍺 Автору на пиво: 2202 2085 0867 1081"
    )

    title_path = get_title_path()
    if title_path:
        sent = await bot.send_photo(chat_id=state["chat_id"], photo=FSInputFile(title_path), caption=caption, reply_markup=builder.as_markup())
    else:
        sent = await bot.send_message(chat_id=state["chat_id"], text=caption, reply_markup=builder.as_markup())
    state["active_messages"].append(sent.message_id)


@dp.message(F.text == "/start")
async def cmd_start(message: Message):
    user_id = message.from_user.id
    state = user_data.get(user_id)
    if state:
        await clear_state(message.bot, state)
    user_data[user_id] = reset_state(message.chat.id)
    await send_home(message.bot, user_data[user_id])


@dp.callback_query(F.data == "open_chars")
async def open_chars(callback: CallbackQuery):
    user_id = callback.from_user.id
    state = user_data[user_id]
    await clear_state(callback.bot, state)

    for key, char in CHARACTERS.items():
        full_path = os.path.join(IMG_DIR, char["image"])
        builder = InlineKeyboardBuilder()
        builder.button(text="Выбрать", callback_data=f"char:{key}")

        if os.path.exists(full_path):
            sent = await callback.message.answer_photo(photo=FSInputFile(full_path), caption=f"👤 {char['name']}\n\n{char['bio']}", reply_markup=builder.as_markup())
        else:
            sent = await callback.message.answer(f"👤 {char['name']}\n\n{char['bio']}", reply_markup=builder.as_markup())
        state["active_messages"].append(sent.message_id)

    await callback.answer()


@dp.callback_query(F.data.startswith("char:"))
async def choose_character(callback: CallbackQuery):
    user_id = callback.from_user.id
    char_key = callback.data.split(":")[1]
    state = user_data[user_id]
    state["character"] = char_key
    state["answers"] = []
    state["question_index"] = 0

    await clear_state(callback.bot, state)
    await callback.answer()
    await send_question(callback.bot, state)


async def send_question(bot, state):
    q_index = state["question_index"]
    questions = get_questions(state["character"])
    if q_index >= len(questions):
        await show_result(bot, state)
        return

    await clear_state(bot, state)

    question = questions[q_index]
    builder = InlineKeyboardBuilder()
    builder.button(text="👀 Показать варианты", callback_data=f"show:{q_index}")
    sent = await bot.send_message(chat_id=state["chat_id"], text=f"❓ {question['text']}", reply_markup=builder.as_markup())
    state["active_messages"].append(sent.message_id)


@dp.callback_query(F.data.startswith("show:"))
async def show_options(callback: CallbackQuery):
    user_id = callback.from_user.id
    q_index = int(callback.data.split(":")[1])
    state = user_data[user_id]
    question = get_questions(state["character"])[q_index]

    await clear_state(callback.bot, state)

    for i, (option_text, img_name) in enumerate(zip(question["options"], question["images"]), start=1):
        full_path = os.path.join(IMG_DIR, img_name)
        builder = InlineKeyboardBuilder()
        builder.button(text="✅ Выбрать", callback_data=f"ans:{q_index}:{i}")

        if os.path.exists(full_path):
            sent = await callback.message.answer_photo(photo=FSInputFile(full_path), caption=option_text, reply_markup=builder.as_markup())
        else:
            sent = await callback.message.answer(option_text, reply_markup=builder.as_markup())
        state["active_messages"].append(sent.message_id)

    home_builder = InlineKeyboardBuilder()
    home_builder.button(text="🏠 На главную", callback_data="home")
    sent_home = await callback.message.answer("🤔 Выбери вариант или вернись на главную:", reply_markup=home_builder.as_markup())
    state["active_messages"].append(sent_home.message_id)

    await callback.answer()


@dp.callback_query(F.data == "home")
async def go_home(callback: CallbackQuery):
    user_id = callback.from_user.id
    state = user_data.get(user_id)
    if state:
        await clear_state(callback.bot, state)
    user_data[user_id] = reset_state(callback.message.chat.id)
    await send_home(callback.bot, user_data[user_id])
    await callback.answer()


@dp.callback_query(F.data.startswith("ans:"))
async def choose_answer(callback: CallbackQuery):
    user_id = callback.from_user.id
    _, q_index_str, ans_str = callback.data.split(":")
    q_index = int(q_index_str)
    answer = int(ans_str)

    state = user_data[user_id]
    state["answers"].append(answer)
    state["question_index"] = q_index + 1

    await clear_state(callback.bot, state)
    await callback.answer()
    await send_question(callback.bot, state)


async def show_result(bot, state):
    char_key = state["character"]
    char_name = CHARACTERS[char_key]["name"]
    profile = CHARACTERS[char_key]["profile"]
    answers = state["answers"]
    questions = get_questions(char_key)

    weights = [1, 2, 1, 2, 1]
    total_weight = sum(weights)
    matched_weight = 0
    matched_names = []
    missed_names = []

    for i in range(len(questions)):
        if answers[i] == profile[i]:
            matched_weight += weights[i]
            matched_names.append(questions[i]["text"].split(". ")[1])
        else:
            missed_names.append(questions[i]["text"].split(". ")[1])

    base_percent = round((matched_weight / total_weight) * 100)
    percent = max(0, min(100, base_percent + random.randint(-7, 7)))

    text = f"💘 Совместимость с {char_name}: {percent}%\n\n"
    if matched_names:
        text += "✅ Совпало: " + ", ".join(matched_names) + "\n"
    if missed_names:
        text += "❌ Разошлось: " + ", ".join(missed_names) + "\n"
    text += "\n🔁 Хочешь ещё раз? /start"

    builder = InlineKeyboardBuilder()
    builder.button(text="🔄 Пройти ещё раз", callback_data="restart")
    builder.button(text="🏠 На главную", callback_data="home")
    builder.adjust(1)
    sent = await bot.send_message(chat_id=state["chat_id"], text=text, reply_markup=builder.as_markup())
    state["active_messages"].append(sent.message_id)


@dp.callback_query(F.data == "restart")
async def restart(callback: CallbackQuery):
    user_id = callback.from_user.id
    state = user_data.get(user_id)
    if state:
        await clear_state(callback.bot, state)
    user_data[user_id] = reset_state(callback.message.chat.id)
    await send_home(callback.bot, user_data[user_id])
    await callback.answer()


async def start_web():
    app = web.Application()
    app.router.add_get("/", lambda request: web.Response(text="Bot is alive"))
    runner = web.AppRunner(app)
    await runner.setup()
    site = web.TCPSite(runner, "0.0.0.0", int(os.getenv("PORT", 10000)))
    await site.start()


async def main():
    token = os.getenv("BOT_TOKEN")
    if not token:
        raise ValueError("Нет BOT_TOKEN")
    bot = Bot(token=token)
    print("Бот запущен...")
    asyncio.create_task(start_web())
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
