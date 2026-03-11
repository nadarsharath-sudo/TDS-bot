from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, filters, ConversationHandler, ContextTypes

TOKEN = "PASTE_YOUR_BOT_TOKEN_HERE"

NATURE, AMOUNT = range(2)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    message = """
Welcome to SJN TDS Assistant

Select nature of payment:

1 Professional services
2 Contractor payment
3 Rent
4 Commission
5 Interest
6 Purchase of goods
"""
    await update.message.reply_text(message)
    return NATURE


async def nature(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data['nature'] = update.message.text
    await update.message.reply_text("Enter payment amount:")
    return AMOUNT


async def amount(update: Update, context: ContextTypes.DEFAULT_TYPE):

    try:
        amount = float(update.message.text)
    except:
        await update.message.reply_text("Please enter a valid number.")
        return AMOUNT

    nature = context.user_data['nature']

    section = ""
    rate = 0
    threshold = 0

    if nature == "1":
        section = "194J"
        rate = 10
        threshold = 30000

    elif nature == "2":
        section = "194C"
        rate = 2
        threshold = 30000

    elif nature == "3":
        section = "194I"
        rate = 10
        threshold = 240000

    elif nature == "4":
        section = "194H"
        rate = 5
        threshold = 15000

    elif nature == "5":
        section = "194A"
        rate = 10
        threshold = 40000

    elif nature == "6":
        section = "194Q"
        rate = 0.1
        threshold = 5000000

    if amount > threshold:
        tds = amount * rate / 100

        result = f"""
TDS APPLICABLE

Section: {section}
Threshold: ₹{threshold}
Rate: {rate}%

Payment Amount: ₹{amount}
TDS to Deduct: ₹{tds}
Net Payment: ₹{amount - tds}
"""
    else:
        result = f"""
TDS NOT APPLICABLE

Section: {section}
Threshold: ₹{threshold}
Payment Amount: ₹{amount}
"""

    await update.message.reply_text(result)

    return ConversationHandler.END


app = ApplicationBuilder().token(TOKEN).build()

conv = ConversationHandler(
    entry_points=[CommandHandler("start", start)],
    states={
        NATURE: [MessageHandler(filters.TEXT & ~filters.COMMAND, nature)],
        AMOUNT: [MessageHandler(filters.TEXT & ~filters.COMMAND, amount)],
    },
    fallbacks=[]
)

app.add_handler(conv)

print("Bot is running...")

app.run_polling()