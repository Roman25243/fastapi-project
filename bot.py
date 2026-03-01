import os
from dotenv import load_dotenv

from telegram import Update, ReplyKeyboardMarkup
from telegram.ext import (
    ApplicationBuilder,
    CommandHandler,
    MessageHandler,
    ContextTypes,
    filters,
)

from memory_storage import MemoryStorage
from file_storage import FileStorage
from sheets_storage import GoogleSheetsStorage
from postgres_storage import PostgresStorage

load_dotenv()

storage = PostgresStorage()
TOKEN = os.getenv("BOT_TOKEN")




# Команда /start

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    scripts = storage.get_all()

    keyboard = [[name] for name in scripts]
    reply_markup = ReplyKeyboardMarkup(keyboard, resize_keyboard=True)

    await update.message.reply_text(
        "Оберіть скрипт:",
        reply_markup=reply_markup
    )

# Обробка тексту

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    name = update.message.text
    script = storage.get_by_name(name)

    if script:
        await update.message.reply_text(script)
    else:
        await update.message.reply_text("Скрипт не знайдено.")

# Запуск

def main():
    app = ApplicationBuilder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))

    print("Бот запущений...")
    app.run_polling()


if __name__ == "__main__":
    main()