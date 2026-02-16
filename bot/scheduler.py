import asyncio

from core.message_processing import process_combined_request

timers = {}  # global storage of tasks

async def schedule_processing(chat_id, username, context):
    await asyncio.sleep(35)  # wait for more messages
    await process_combined_request(chat_id, username, context.bot)