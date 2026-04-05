import asyncio
from aiogram import Router
from aiogram.types import InputMediaPhoto, InputMediaVideo, InputMediaAudio
from aiogram.exceptions import TelegramRetryAfter

from loader import Account, DailyReport, bot

router = Router()
GROUP_ID = -1002896465175


# --- Retry helper for Telegram flood errors ---
async def safe_call(func, *args, **kwargs):
    while True:
        try:
            return await func(*args, **kwargs)
        except TelegramRetryAfter as e:
            print(f"[WAIT] Flood control: wait {e.retry_after} seconds for {func.__name__}")
            await asyncio.sleep(e.retry_after + 1)
        except Exception as e:
            print(f"[ERROR] {func.__name__} failed: {e}")
            return None


async def create_daily_report_0_endd():
    datas = await DailyReport.get_all(ex="AND CAST(ins_date AS DATE) = '2025-06-18'")
    for data in datas:
        note = data.qeyd
        latitude, longitude = data.location.split(",")

        images = [i for i in data.photo.split("|") if i]
        videos = [i for i in data.video.split("|") if i]
        voices = [i for i in data.voice_m.split("|") if i]
        video_notes = [i for i in data.video_m.split("|") if i]

        # Get user info
        user_data = await Account.get_data(idn=data.manager)

        # Check and create forum topic if thread_id is not set
        thread_id = user_data.thread_id
        if not thread_id:
            topic = await safe_call(
                bot.create_forum_topic,
                chat_id=GROUP_ID,
                name=user_data.name
            )
            if not topic:
                continue  # Skip this report if topic creation failed

            # Save thread_id
            await Account.column_updater(
                idn=data.manager,
                col_name="thread_id",
                data=topic.message_thread_id
            )
            thread_id = topic.message_thread_id

        # Reload updated user data (with thread_id)
        user_data = await Account.get_data(idn=data.manager)
        thread_id = user_data.thread_id

        # Send location to both threads
        if longitude and latitude:
            await safe_call(bot.send_location, chat_id=GROUP_ID, message_thread_id=thread_id, longitude=longitude, latitude=latitude)
            await safe_call(bot.send_location, chat_id=GROUP_ID, message_thread_id=2, longitude=longitude, latitude=latitude)

        # Prepare media
        images2 = [InputMediaPhoto(media=i) for i in images]
        videos2 = [InputMediaVideo(media=i) for i in videos]
        voices2 = [InputMediaAudio(media=i) for i in voices]

        # Send media to both threads
        if images2:
            await safe_call(bot.send_media_group, chat_id=GROUP_ID, message_thread_id=thread_id, media=images2)
            await safe_call(bot.send_media_group, chat_id=GROUP_ID, message_thread_id=2, media=images2)

        if videos2:
            await safe_call(bot.send_media_group, chat_id=GROUP_ID, message_thread_id=thread_id, media=videos2)
            await safe_call(bot.send_media_group, chat_id=GROUP_ID, message_thread_id=2, media=videos2)

        if voices2:
            await safe_call(bot.send_media_group, chat_id=GROUP_ID, message_thread_id=thread_id, media=voices2)
            await safe_call(bot.send_media_group, chat_id=GROUP_ID, message_thread_id=2, media=voices2)

        # Send video notes to both threads
        for note_video in video_notes:
            await safe_call(bot.send_video_note, chat_id=GROUP_ID, message_thread_id=thread_id, video_note=note_video)
            await safe_call(bot.send_video_note, chat_id=GROUP_ID, message_thread_id=2, video_note=note_video)

        # Send text notes
        await safe_call(bot.send_message, chat_id=GROUP_ID, message_thread_id=thread_id, text=f"{note}")
        await safe_call(bot.send_message, chat_id=GROUP_ID, message_thread_id=2, text=f"{user_data.name}:\n\n{note}")

        # Short delay between each report
        await asyncio.sleep(3)
