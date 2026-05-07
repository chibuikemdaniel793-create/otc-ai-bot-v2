from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes

# YOUR BOT TOKEN
BOT_TOKEN = "8729302934:AAGTTdfV8lPAR2hg4_zVVqT2ipLG1-lAV4s"

# START COMMAND
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Bot is running successfully!")

# MAIN FUNCTION
if __name__ == "__main__":
    app = Application.builder().token(BOT_TOKEN).build()

    app.add_handler(CommandHandler("start", start))

    print("BOT STARTED SUCCESSFULLY")

    app.run_polling()
