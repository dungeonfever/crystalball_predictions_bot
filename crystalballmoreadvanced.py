import os
import random
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

PREDICTIONS = [
    "You shall not pass.",
    "Depends...",
    "It would be worse than you thought.",
]

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Let's start, stranger.\n"
        "Ask me: /ask <your inquiry>\n"
        "For example: /ask are the wizards coming for a party?"
    )

async def help_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Use /ask <your question>, and I will answer")

async def ask(update: Update, context: ContextTypes.DEFAULT_TYPE):
    question = " ".join(context.args).strip()
    answer = random.choice(PREDICTIONS)
    if question:
        msg = f"You've asked: {question}\n\n{answer}"
    else:
        msg = f"{answer}"
    await update.message.reply_text(msg)

def main():
    TOKEN = "7282980388:AAHPri9qElmTcGJ-P6T48YMtQ-lqWixQQUM"  
    if not TOKEN:
        raise RuntimeError("No token.")
    app = ApplicationBuilder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_cmd))
    app.add_handler(CommandHandler("ask", ask))

    app.run_polling()

if __name__ == "__main__":
    main()
