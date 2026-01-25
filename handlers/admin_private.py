from aiogram import F, Router, types
from aiogram.filters import Command, StateFilter, or_f
from aiogram.fsm.state import StatesGroup, State
from aiogram.fsm.context import FSMContext
from aiogram.enums import ParseMode

from sqlalchemy.ext.asyncio import AsyncSession

from filters.chat_types import ChatType, IsAdmin

from kbds.reply import get_keybord, del_kb
from kbds.inline import get_callback_keyboard

from database.orm_query import orm_add_product, orm_get_products, orm_delete_product, orm_get_product, orm_update_product

admin_router = Router()
admin_router.message.filter(ChatType(['private']), IsAdmin())

ADMIN_KB = get_keybord(
    'Добавить товар',
    'Асортимент',
    sizes = (2,),
    placeholder= 'Виберете что вам нужно',
)

class AddProduct(StatesGroup):
    name = State()
    description = State()
    price = State()
    image = State()

    product_for_change = None



@admin_router.message(Command('admin'))
async def admin(message: types.Message):
    await message.answer('Что хотите сделать?', reply_markup= ADMIN_KB)


@admin_router.message(F.text == 'Асортимент')
async def starring_at_product(message: types.Message, session: AsyncSession):
    
    products = await orm_get_products(session)

    if not products:
        await message.answer('Товара пока нет')
        return

    try:
        for product in products:
            await message.answer_photo(
                product.image,
                caption= f'<strong>{product.name}</strong>\n{product.description}\nСтоимость: {round(product.price, 2)}',
                parse_mode=ParseMode.HTML,
                reply_markup=get_callback_keyboard(btns={'Удалить': f'delete_{product.id}', 'Изменить': f'change_{product.id}'})
            )
        await message.answer('Ок, вот список товаров')
    except Exception as e:
        await message.answer(f'Какие-то неполадки {e}')


@admin_router.callback_query(F.data.startswith('delete_'))
async def delete_product(callback: types.CallbackQuery, session: AsyncSession):
    product_id = callback.data.split('_')[-1]

    try:
        await orm_delete_product(session=session, product_id=int(product_id))
        await callback.answer('Продукт Удален!')
        await callback.message.answer('Продукт Удален!')
    except Exception as e:
        await callback.answer(f'Какая то неполадка {e}')
        await callback.message.answer(f'Какая то неполадка {e}')


@admin_router.callback_query(StateFilter(None), F.data.startswith('change_'))
async def delete_product_callback(callback: types.CallbackQuery, session: AsyncSession, state: FSMContext):
    product_id = callback.data.split('_')[-1]

    product_for_change = await orm_get_product(session=session, product_id=int(product_id))

    AddProduct.product_for_change = product_for_change

    await callback.answer()
    await callback.message.answer('Введите названия продукта:', reply_markup=del_kb)
    await state.set_state(AddProduct.name)



@admin_router.message(StateFilter(None), F.text == 'Добавить товар')
async def add_product(message: types.Message, state: FSMContext):
    await message.answer('Введите название товара', reply_markup=del_kb)
    await state.set_state(AddProduct.name)


@admin_router.message(StateFilter('*'), Command('отмена'))
@admin_router.message(StateFilter('*'), F.text.casefold() == 'отмена')
async def cansel_handler(message: types.Message, state: FSMContext):
    curent_state = await state.get_state()
    if curent_state is None:
        return
    if AddProduct.product_for_change:
        AddProduct.product_for_change = None
    await state.clear()
    await message.answer('Действия отменени', reply_markup=ADMIN_KB)


@admin_router.message(StateFilter('*'), Command('назад'))
@admin_router.message(StateFilter('*'), F.text.casefold() == 'назад')
async def cansel_handler(message: types.Message, state: FSMContext):
    curent_state = await state.get_state()

    if curent_state == AddProduct.name:
        message.answer('Предидущего шага нет')
        return
    
    previous = None
    for step in AddProduct.__all_states__:
        if step == curent_state:
            await state.set_state(previous)
            await message.answer('Ок,ви вернулись к прошлому шагу')
            return
        previous = step



@admin_router.message(AddProduct.name, or_f(F.text, F.text == '.'))
async def add_name(message: types.Message, state: FSMContext):

    if message.text == '.':
        await state.update_data(name=AddProduct.product_for_change.name)
    else:
        if len(message.text) >= 100:
            await message.answer('Названия товара не должно привишать 100 символов\nВведите заново')
            return
        await state.update_data(name=message.text)
    await message.answer('Введите описания товара')
    await state.set_state(AddProduct.description)


@admin_router.message(AddProduct.description, or_f(F.text, F.text == '.'))
async def add_description(message: types.Message, state: FSMContext):

    if message.text == '.':
        await state.update_data(description=AddProduct.product_for_change.description)
    else:
        await state.update_data(description=message.text)

    await message.answer('Введите стоимость товара')
    await state.set_state(AddProduct.price)


@admin_router.message(AddProduct.price, or_f(F.text, F.text == '.'))
async def add_price(message: types.Message, state: FSMContext):

    if message.text == '.':
        await state.update_data(price=AddProduct.product_for_change.price)
        await message.answer('Загрузите изображения товара')
        await state.set_state(AddProduct.image)      
    else:
        try:
            await state.update_data(price=float(message.text))
            await message.answer('Загрузите изображения товара')
            await state.set_state(AddProduct.image)
        except:
            message.answer('Введите коректное значения цени')
            return



@admin_router.message(AddProduct.image, or_f(F.photo, F.text == '.'))
async def add_photo(message: types.Message, state: FSMContext, session: AsyncSession):
    if message.text and message.text == '.':
        await state.update_data(image=AddProduct.product_for_change.image)
    else:
        await state.update_data(image=message.photo[-1].file_id)
    data = await state.get_data()
    if AddProduct.product_for_change:
        try:
            await orm_update_product(session=session, product_id=AddProduct.product_for_change.id, data=data) 
            await message.answer('Товар изменен')
            await state.clear()
            AddProduct.product_for_change = None
        except Exception as e:
            await message.answer(f'1 Ошибка {e}')
            await state.clear()
            AddProduct.product_for_change = None
    else: 
        try:      
            await orm_add_product(session=session, data=data)
            await message.answer('Товар добавлен', reply_markup=ADMIN_KB)
            await state.clear()
        except Exception as e:
            await message.answer(f'2 Ошибка {e}')
            await state.clear()




