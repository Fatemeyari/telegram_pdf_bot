from aiogram import Router , types

from keyboards import show_keyboard


router = Router()

user_images={}

@router.message(lambda m :m.text and  m.text.startswith("/start"))
async def start(message : types.Message):
    await message.answer(
        "Hi, welcome to the bot! 👋\nPlease choose one option:",
        reply_markup=show_keyboard()
    )





@router.callback_query(lambda query : query.data and query.data=="create_pdf")
async def create_pdf(query:types.CallbackQuery):
     uid=query.from_user.id
     user_images[uid]=[]
     await query.message.answer(
         "📥 Send me photos one-by-one.\n"
         "When finished, send /done.\n"
         "To cancel, send /cancel."

     )



@router.message(lambda m : m.text and m.text=="/cancel")
async def cancel(message:types.Message):
    uid=message.from_user.id
    user_images.pop(uid,None)
    await message.answer("❌ Operation canceled. Memory cleared.")
