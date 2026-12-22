import asyncio
import os
from aiogram import Bot, Dispatcher
from aiogram.filters import CommandStart
from aiogram.types import Message

TOKEN = os.getenv("BOT_TOKEN")

dp = Dispatcher(9164660899:AAE32Pgct8PYJYAkrWIFeI_N68lIfyDr45w)


@dp.message(CommandStart())
async def cmd_start(message: Message) -> None:
    await message.answer(
        f"Salom, {message.from_user.first_name}! Bot ishlayapti."
    )


async def main() -> None:
    if not TOKEN:
        raise RuntimeError("BOT_TOKEN muhit o'zgaruvchisi topilmadi.")
    bot = Bot(token=TOKEN)
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
