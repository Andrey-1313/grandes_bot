import asyncio
from telegram.ext import ApplicationBuilder, MessageHandler, ContextTypes, filters
from telegram.request import HTTPXRequest

from config import GRANDES_TELEGRAM_KEY, openai_client
from bot.handlers import handle_message
from bot.scheduler import timers


request = HTTPXRequest(connect_timeout=10, read_timeout=90, write_timeout=90, pool_timeout=10)

if __name__ == '__main__':
    app = ApplicationBuilder().token(GRANDES_TELEGRAM_KEY).concurrent_updates(True).request(request).build()
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))
    print("Bot is running...")
    app.run_polling()