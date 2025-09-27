import asyncio
from aiogram import Bot, Dispatcher
from aiogram.filters import Command
from aiogram.types import Message
from checkWords import checkWord
from transliterate import to_latin, to_cyrillic

TOKEN = "8316142696:AAHzodioNWsXOkx9HYjAE6yUKt-tDMfv9mE"

# Bot va Dispatcher yaratish
bot = Bot(token=TOKEN)
dp = Dispatcher()


# Command handler
@dp.message(Command("start"))
async def command_start_handler(message: Message):
    await message.answer("Assalomu alaykum!\n\nImlo - botidan foydalanganingizdan xursandmiz!")


@dp.message(Command("help"))
async def command_help_handler(message: Message):
    await message.answer("Botdan foydalanish uchun so'z yuboring.")


@dp.message()
async def checkImlo(message: Message):
    words = message.text.split()
    response = ""

    for word in words:
        # Agar faqat ASCII bo'lsa -> lotin deb qabul qilamiz va kirillga o'tkazamiz
        if word.isascii():
            checked_word = to_cyrillic(word)
        else:
            checked_word = to_latin(word)

        result = checkWord(checked_word)

        if result["available"]:
            response += f"✅ {checked_word.capitalize()}\n"
        else:
            response += f"\n❌ {checked_word.capitalize()}\n\n"
            for text in result["matches"]:
                response += f"✅ {text.capitalize()}\n"

    await message.answer(response)


# Run the bot
async def main() -> None:
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
