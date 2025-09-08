import logging
import requests
import os
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes

# Thay bằng API KEY của bạn
TELEGRAM_TOKEN = "7818661718:AAG_oUIJV4pZD9fHT59k2fddL3i8nlf_K4o"
#OMDB_API_KEY = "a1b20f26"
OMDB_API_KEY = os.getenv("OMDB_API_KEY")
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Xin chào! Nhập tên phim để tìm kiếm 🎬")

async def search_movie(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.message.text.strip()
    url = f"http://www.omdbapi.com/?t={query}&apikey={OMDB_API_KEY}"
    response = requests.get(url).json()
    
    if response.get("Response") == "True":
        title = response.get("🤖📽️Title")
        year = response.get("Year")
        plot = response.get("Plot")
        poster = response.get("Poster")

        reply = f"🎬 *{title}* ({year})\n\n📝 {plot}"
        await update.message.reply_text(reply, parse_mode="Markdown")

        if poster and poster != "N/A":
            await update.message.reply_photo(poster)
    else:
        await update.message.reply_text("❌ Không tìm thấy phim!")

def main():
    app = Application.builder().token(TELEGRAM_TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, search_movie))
    app.run_polling()

if __name__ == "__main__":
    main()
