from aiogram import Router , types

from keyboards import show_keyboard


router = Router()

@router.message(lambda m :m.text and  m.text.startswith("/start"))
async def start(message : types.Message):
    await message.answer(
        "Hi, welcome to the bot! 👋\nPlease choose one option:",
        reply_markup=show_keyboard()
    )



