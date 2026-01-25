from aiogram.types import InlineKeyboardButton
from aiogram.utils.keyboard import InlineKeyboardBuilder

# inline_kbd = InlineKeyboardMarkup(
#     inline_keyboard=[
#         [
#             InlineKeyboardButton(text='Hello', url='https://www.youtube.com/'),
#             InlineKeyboardButton(text='World', callback_data='world'),
#         ],
#         [
#             InlineKeyboardButton(text='Bye', callback_data='bye'),
#             InlineKeyboardButton(text='Guys', callback_data='guys')
#         ]
#     ]
# )


def get_callback_keyboard(
        *,
        btns: dict[str, str],
        sizes: tuple[int] = (2,),
):
    keyboard = InlineKeyboardBuilder()

    for text, data in btns.items():
        keyboard.add(InlineKeyboardButton(text=text, callback_data=data))

    return keyboard.adjust(*sizes).as_markup()
