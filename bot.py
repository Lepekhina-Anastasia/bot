import os
import random
import logging
from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes

# --- 1. Настройки и токен ---
# Вставьте сюда ваш токен от @BotFather
TOKEN = "8423234820:AAF5ZDKwYYYwirvay2kL0Lyn-zC4Q1RXRKM"

# Включаем логирование, чтобы видеть, что бот работает
logging.basicConfig(level=logging.INFO)

# --- 2. Наши "базы данных" (списки) ---
# Укажите пути к вашим видео файлам
POSITIVE_VIDEOS = [
    "videos/positive/1.mp4",
    "videos/positive/2.mp4"
]

COZY_VIDEOS = [
    "videos/cozy/1.mp4"
]

MOTIVATION_VIDEOS = [
    "videos/motivation/1.mp4",
    "videos/motivation/2.mp4",
    "videos/positive/3.mp4"
]

# Списки пожеланий. Должны соответствовать категориям видео.
POSITIVE_PHRASES = [
    "☀️ Доброе утро! Твой день — это чистый лист. Напиши на нём что-то прекрасное!",
    "💃 Сегодня ты — главная звезда танцпола! Пусть твоя уверенность зажигает всех вокруг!",
    "🔥 Почувствуй этот драйв! Ты способна на большее, чем думаешь!"
]

COZY_PHRASES = [
    "☕️ Сделай глоток своего любимого кофе и позволь себе просто быть. Сегодня — день для маленьких радостей.",
    "🕯️ Уютный вечер — лучшее время для тёплых мыслей и объятий с пледом."
]

MOTIVATION_PHRASES = [
    "🚀 Ты — архитектор своей жизни. Даже маленький шаг сегодня — это фундамент для большого будущего.",
    "✨ Верь в свою мечту, даже если её никто не видит. Она обязательно сбудется."
]

# Собираем всё в одну структуру для удобства
ALL_CATEGORIES = [
    (POSITIVE_VIDEOS, POSITIVE_PHRASES),
    (COZY_VIDEOS, COZY_PHRASES),
    (MOTIVATION_VIDEOS, MOTIVATION_PHRASES),
]

# --- 3. Логика бота ---
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Приветственное сообщение при команде /start"""
    await update.message.reply_text(
        "👋 Привет! Я — твой кофейный бариста-психолог ☕️🧠\n"
        "Напиши мне /day, и я дам тебе позитивный прогноз на день!\n"
        "А если хочешь что-то особенное, попробуй /coffee или /dance."
    )

async def daily_prediction(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Главная функция: случайное пожелание + случайное видео из одной категории"""
    # 1. Выбираем случайную категорию
    videos, phrases = random.choice(ALL_CATEGORIES)
    
    # 2. Из выбранной категории берём случайное видео и случайную фразу
    chosen_video = random.choice(videos)
    chosen_phrase = random.choice(phrases)
    
    # 3. Отправляем видео с подписью (капшн)
    try:
        with open(chosen_video, 'rb') as video_file:
            await update.message.reply_video(
                video=video_file,
                caption=chosen_phrase
            )
    except FileNotFoundError:
        await update.message.reply_text(
            "❌ Ой, я потерял своё видео! Проверьте, что папки с видео существуют."
        )
        

# --- 4. Запуск бота ---
def main():
    # Создаём "приложение" (это и есть наш бот)
    app = Application.builder().token(TOKEN).build()

    # Регистрируем команды
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("day", daily_prediction))
    app.add_handler(CommandHandler("coffee", daily_prediction))  # Можно сделать команду для кофейных предсказаний
    app.add_handler(CommandHandler("dance", daily_prediction))   # И для танцевальных

    # Запускаем бота (бесконечный цикл)
    print("🤖 Бот запущен и ждёт команды...")
    app.run_polling()

if __name__ == "__main__":
    main()