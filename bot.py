from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes
from deep_translator import GoogleTranslator

TOKEN = "8925299516:AAGPpFkFT0_Y7-rvadmgw1AtTJdUpblmEBI"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "👋 Привет! Я бот-переводчик.\n"
        "Отправь мне текст на русском или английском языке."
    )

async def translate(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text

    try:
        # Если есть русские буквы — переводим на английский
        if any("а" <= c.lower() <= "я" for c in text):
            result = GoogleTranslator(source="ru", target="en").translate(text)
        else:
            result = GoogleTranslator(source="en", target="ru").translate(text)

        await update.message.reply_text(result)

    except Exception:
        await update.message.reply_text("❌ Не удалось выполнить перевод.")

def main():
    app = Application.builder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, translate))

    print("Бот запущен!")
    app.run_polling()

if __name__ == "__main__":
    main()