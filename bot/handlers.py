import io

from aiogram import Router , types
from pdf2image import convert_from_bytes

from keyboards import show_keyboard
from .utils import validate_image_bytes, images_to_pdf


router = Router()

user_images={}
user_buffers={}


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


@router.message(lambda m :m.text and m.text=="/done")
async def done(message: types.Message):
    uid = message.from_user.id
    images = user_images.get(uid)
    if not images:
        await message.answer("⚠️ No images to create PDF!")
        return

    pdf_bytes = images_to_pdf(images)
    await message.answer_document(
        types.BufferedInputFile(pdf_bytes, filename="result.pdf")
    )
    user_images.pop(uid)


@router.message(lambda m: m.photo)
async def handle_photo(message: types.Message):
    uid = message.from_user.id
    if uid not in user_images:
        await message.answer("⚠️ Please start with /newpdf first.")
        return

    photo = message.photo[-1]
    file_bytes = await message.bot.download(photo.file_id)
    img_bytes = file_bytes.read()

    ok, reason = validate_image_bytes(img_bytes)
    if not ok:
        await message.answer(f"❌ Invalid image: {reason}")
        return

    user_images[uid].append(img_bytes)
    await message.answer(f"📸 Image added! Total images: {len(user_images[uid])}")



@router.callback_query(lambda query : query.data and query.data=="create_image")
async def pdf_to_image(query : types.CallbackQuery):
    uid = query.from_user.id
    user_buffers[uid] = []
    await query.message.answer(
        "📥 Please send a PDF file now.\n"
        "I will convert it to images for you."
    )



@router.message(lambda m : m.document and m.document.mime_type == "application/pdf")
async def handle_pdf_file(message : types.Message):
    uid=message.from_user.id
    if uid not in user_buffers:
        await message.answer("⚠️ Please press the 'Create Image' button first.")
        return
    pdf_file=message.document
    file=await message.bot.download(pdf_file.file_id)

    pdf_bytes = file.read()

    await message.answer("⏳ Converting PDF pages to images...")

    try:
        pages=convert_from_bytes(pdf_bytes,dpi=200)
    except Exception as e:
        await message.answer(f"❌ Error converting PDF: {e}")
        return

    await message.answer(f"📄 Total pages: {len(pages)}")

    for i , page in enumerate(pages , start=1):
        img_io=io.BytesIO()
        page.save(img_io, format="JPEG", quality=90)
        img_io.seek(0)

        await message.answer_photo(
            types.BufferedInputFile(img_io.getvalue(), filename=f"page_{i}.jpg"),
            caption=f"📸 Page {i}"
        )

    user_buffers.pop(uid, None)

