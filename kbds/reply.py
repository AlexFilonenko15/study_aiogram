from aiogram.types import ReplyKeyboardMarkup, KeyboardButton, ReplyKeyboardRemove, KeyboardButtonPollType
from aiogram.utils.keyboard import ReplyKeyboardBuilder

start_kb = ReplyKeyboardMarkup(
    keyboard=[
        [
            KeyboardButton(text='Меню'),
            KeyboardButton(text='О магазине'),

        ],
        [
            KeyboardButton(text='Варианти доставки'),
            KeyboardButton(text='Варианти оплати'), 
        ]
    ],
    resize_keyboard=True,
    input_field_placeholder='Виберете что вас интересует:'
)

del_kb = ReplyKeyboardRemove()

start_kb2 = ReplyKeyboardBuilder()
start_kb2.add(
    KeyboardButton(text='О нас'),
    KeyboardButton(text='О магазине'),
    KeyboardButton(text='Варианти доставки'),
    KeyboardButton(text='Варианти оплати'),
)
start_kb2.adjust(2, 2)

start_kb3 = ReplyKeyboardBuilder()
start_kb3.attach(start_kb2)
start_kb3.row(KeyboardButton(text='Отзиви'))


test_kb = ReplyKeyboardMarkup(
    keyboard=[
        [
            KeyboardButton(text='Создать опрос', request_poll=KeyboardButtonPollType())
        ],
        [
            KeyboardButton(text='Отправить номер ☎️', request_contact=True),
            KeyboardButton(text='Отправить локацию 🗺️', request_location=True)
        ]
    ]
)



def get_keybord(
        *btns: str,
        sizes: tuple[int] = (2,),
        placeholder: str = None,
):
    keyboard = ReplyKeyboardBuilder()

    for text in btns:
        keyboard.add(KeyboardButton(text=text))

    return keyboard.adjust(*sizes).as_markup(
        resize_keyboard=True,
        input_field_placeholder = placeholder
    )

