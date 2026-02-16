import asyncio
from telegram import Update
from telegram.ext import ContextTypes

from bot.scheduler import schedule_processing, timers
from db.db_func import store_in_buffer

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    chat_id = user.id
    username = user.username if user.username else "—"
    tg_message_id = update.message.message_id

    user_message = update.message.text

    store_in_buffer(chat_id, user_message, tg_message_id)

    # restart timer
    if chat_id in timers:
        timers[chat_id].cancel()

    timers[chat_id] = asyncio.create_task(
        schedule_processing(chat_id, username, context)
    )
