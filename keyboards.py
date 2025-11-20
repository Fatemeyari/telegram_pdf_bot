from aiogram.types import InlineKeyboardButton , InlineKeyboardMarkup

def show_keyboard():
    return  InlineKeyboardMarkup(
        inline_keyboard=[

            [InlineKeyboardButton(text="Create images tp PDF", callback_data="create_pdf"),
             InlineKeyboardButton(text="Create PDF to images", callback_data="create_image"),]

        ]

    )
