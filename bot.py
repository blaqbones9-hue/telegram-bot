from telegram import Update, KeyboardButton, ReplyKeyboardMarkup, WebAppInfo
from telegram.ext import Application, CommandHandler, ContextTypes

TOKEN = "8406219269:AAHsS9r7cnFuSIYlTFKr2XFq8ckRLK3s2T0" # put your bot token here

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    button = KeyboardButton(
        text="Open Mini App 🚀",
        web_app=WebAppInfo(url="https://yourapp.vercel.app")  # replace with your deployed app URL
    )
    reply_markup = ReplyKeyboardMarkup([[button]], resize_keyboard=True)
    await update.message.reply_text("Tap below to open the app:", reply_markup=reply_markup)

def main():
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.run_polling()

if __name__ == "__main__":
    main()
