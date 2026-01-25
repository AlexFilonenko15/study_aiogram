from aiogram import F, types, Router
from aiogram.filters import CommandStart, Command, or_f
from aiogram.enums import ParseMode
from aiogram.utils.formatting import as_list, as_marked_section, Bold

from sqlalchemy.ext.asyncio import AsyncSession

from database.orm_query import orm_get_products
from filters.chat_types import ChatType
from kbds import reply, inline



user_private_router = Router()
user_private_router.message.filter(ChatType(['private']))


@user_private_router.message(CommandStart())
async def start(message: types.Message):
    await message.answer('Hello', reply_markup=reply.get_keybord('Hello', 'How are you', 'Okay', sizes=(1,2), placeholder='Виберете что вам нужно'))


@user_private_router.message(or_f(Command('menu'), F.text.lower() == 'меню'))
async def menu_cmd(message: types.Message, session: AsyncSession):
    for product in await orm_get_products(session):
         await message.answer_photo(
            product.image,
            caption= f'<strong>{product.name}</strong>\n{product.description}\nСтоимость: {round(product.price, 2)}',
            parse_mode=ParseMode.HTML
         )   
    await message.answer('<b>Вот меню: </b>', reply_markup=reply.del_kb, parse_mode=ParseMode.HTML)


@user_private_router.message(Command('about'))
async def about_cmd(message: types.Message):
    await message.answer('Невеликий магазин із великим ставленням до кожного клієнта. Якісні товари, чесний сервіс і завжди на зв’язку ✨', reply_markup=inline.inline_kbd)

@user_private_router.message(or_f(Command('payment'), F.text.lower() == 'варианти оплати'))
async def payment(message: types.Message):

    text = as_marked_section(
        Bold('Варианти оплати'),
        'Картой в боте',
        'При получение карта/кеш',
        'В заведение',
        marker='✅'
    )
    await message.answer(text.as_html(), parse_mode=ParseMode.HTML, reply_markup=reply.del_kb)


@user_private_router.message(or_f(Command('shipping'), F.text.lower() == 'варианти доставки'))
async def shipping(message: types.Message):

    text = as_list(
        as_marked_section(
            Bold('Варианти доставки/заказа'),
            'Курьер',
            'Самовинос',
            'Покушаю у вас',
            marker='✅'
        ),
        as_marked_section(
            Bold('Нельзя'),
            'Почта',
            'Голуби',
            marker='❌'
        ),
        sep= '\n--------------------------\n'
    )
    await message.answer(text.as_html(), parse_mode=ParseMode.HTML, reply_markup=reply.del_kb)

@user_private_router.message(F.chat.id == 386567920, Command('admin_panel'))
async def text(message: types.Message):
    await message.answer('Hello')


@user_private_router.message(F.location)
async def get_locate(message: types.Message):
    await message.answer(f'Локация получена: {message.location}')

@user_private_router.message(F.contact)
async def get_contact(message: types.Message):
    await message.answer(f'Контакт получен: {message.contact}')