from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, ContextTypes, filters
import os

TOKEN = os.environ.get("8487008178:AAH_bd-H4fvTi1czn2NJ3l362xtkaay9MpQ")
ADMIN_ID = int(os.environ.get("6272041658"))

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Welcome to Customer Support. Send your message.")

async def forward(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.message.from_user
    
    msg = f"New Support Message\n\nName: {user.first_name}\nID: {user.id}\n\nMessage:\n{update.message.text}"
    
    await context.bot.send_message(chat_id=ADMIN_ID, text=msg)
    await update.message.reply_text("Your message has been sent to support.")

async def reply(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.message.reply_to_message:
        original = update.message.reply_to_message.text
        if "ID:" in original:
            user_id = int(original.split("ID: ")[1].split("\n")[0])
            await context.bot.send_message(chat_id=user_id, text=update.message.text)

app = ApplicationBuilder().token(TOKEN).build()
app.add_handler(CommandHandler("start", start))
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, forward))
app.add_handler(MessageHandler(filters.REPLY & filters.TEXT, reply))

app.run_polling()