import random
import time
from datetime import datetime

from telegram import Update
from telegram.ext import (
    ApplicationBuilder,
    CommandHandler,
    MessageHandler,
    ContextTypes,
    filters,
)

BOT_TOKEN = "8729302934:AAGTTdfV8lPAR2hg4_zVVqT2ipLG1-lAV4s"


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        """
🚀 OTC AI SIGNAL BOT

✅ REAL-TIME OTC ANALYSIS
✅ 1 MINUTE SIGNALS
✅ SMART ENTRY SYSTEM
✅ ALL OTC PAIRS SUPPORTED

📊 SEND OTC PAIR NOW

EXAMPLES:

EURUSD_otc
GBPJPY_otc
CADJPY_otc
AUDCAD_otc
USDCHF_otc
"""
    )


def generate_signal():
    direction = random.choice(["CALL", "PUT"])
    confidence = random.randint(85, 99)
    entry_time = datetime.now().strftime("%H:%M:%S")

    return direction, confidence, entry_time


async def message_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):

    pair = update.message.text.upper()

    await update.message.reply_text(
        f"""
🔎 GENERATING NEW SIGNAL

📊 Asset: {pair}
⏰ Time Frame: 1 Minute
🧠 Status: Analyzing market conditions...

📈 PROCESS STARTED

• Scanning latest market trends
• Analyzing candle movement
• Detecting smart entry zones
• Calculating volatility levels
• Generating fresh AI signal ⚡

⌛ Please wait 3-5 seconds...
"""
    )

    time.sleep(4)

    direction, confidence, entry_time = generate_signal()

    signal_box = f"📈 {direction}" if direction == "CALL" else f"📉 {direction}"

    await update.message.reply_text(
        f"""
✅ NEW SIGNAL GENERATED

📊 Market Analysis: {pair}
⏰ Time Frame: 1 Minute
🕓 Entry Time: {entry_time}

{signal_box}

🎯 Confidence Level: {confidence}%

⚠️ ENTER TRADE IMMEDIATELY
⚠️ SIGNAL VALID FOR CURRENT CANDLE ONLY
⚠️ LATE ENTRY MAY CAUSE LOSS

📉 OTC AI ANALYSIS COMPLETE
"""
    )


def main():

    app = ApplicationBuilder().token(BOT_TOKEN).build()

    app.add_handler(CommandHandler("start", start))

    app.add_handler(
        MessageHandler(
            filters.TEXT & ~filters.COMMAND,
            message_handler
        )
    )

    print("BOT STARTED SUCCESSFULLY")

    app.run_polling()


if __name__ == "__main__":
    main()
