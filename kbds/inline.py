from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton

inline_kbd = InlineKeyboardMarkup(
    inline_keyboard=[
        [
            InlineKeyboardButton(text='Hello', url='https://www.youtube.com/'),
            InlineKeyboardButton(text='World', callback_data='world'),
        ],
        [
            InlineKeyboardButton(text='Bye', callback_data='bye'),
            InlineKeyboardButton(text='Guys', callback_data='guys')
        ]
    ]
)