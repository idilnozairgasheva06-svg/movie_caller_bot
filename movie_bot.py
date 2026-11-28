import asyncio
from aiogram import Bot, Dispatcher, F
from aiogram.types import (Message,ReplyKeyboardMarkup, KeyboardButton, InlineKeyboardMarkup, InlineKeyboardButton)
from dotenv import load_dotenv
import os

load_dotenv()

bot=Bot(token=os.getenv('BOT_TOKEN'))

dp=Dispatcher()

@dp.message(F.text=='/start')
async def start_work(message: Message):
    user=message.from_user
    markup=ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text='🎞 Genres')],[KeyboardButton(text='✍️ Feedback')],
            [KeyboardButton(text='🔥 Top 3')],[KeyboardButton(text='❓ Help')]
        ], resize_keyboard=True
    )
    await message.answer(f'{user. first_name}, welcome to @movie_caller_bot', reply_markup=markup)

@dp.message(F.text == '🎞 Genres')  
async def genres(message: Message):
    buttons = InlineKeyboardMarkup(
       inline_keyboard=[
           [InlineKeyboardButton(text='😂 Comedy', callback_data='comedy')],
           [InlineKeyboardButton(text='👻 Horror', callback_data='horror')],
           [InlineKeyboardButton(text='🚀 Sci-Fi', callback_data='sci-fi')],
           [InlineKeyboardButton(text='🧸 Cartoons', callback_data='cartoon')]
       ]
   )
    await message.answer(f'Choose your favorite genre >>', reply_markup=buttons)

@dp.callback_query(F.data=='comedy')
async def comedy_movie(call: CallbackQuery ):
    buttons = InlineKeyboardMarkup(
       inline_keyboard=[
           [InlineKeyboardButton(text='10 Things I Hate About You (1999)', callback_data='10')],
           [InlineKeyboardButton(text='How to Lose a Guy in 10 Days (2003)', callback_data='2.10')],
           [InlineKeyboardButton(text='When Harry Met Sally.. (1989)', callback_data='hally')],
           [InlineKeyboardButton(text='Pretty Woman (1990)', callback_data='pretty')]
       ]
   )
    await call.message.delete()
    await call.message.answer(f'Enjoy these movies', reply_markup=buttons)

@dp.callback_query(F.data=='10')
async def comedy_movie(call: CallbackQuery ):
    await call.message.answer_photo('AgACAgIAAxkBAAMIawqstmGpV2Ti92kvdL0jWCbPXVoAAlkmaxuCullI9Sp4UM6K53MBAAMCAAN4AAM9BA', 
                                    caption=f'<b>10 Things I Hate About You (1999)</b>\n\n'
                                    'As soon as Cameron, a newbie at Padua High School,\n'
                                    'finds Bianca, he falls in love with her.\n '
                                    'However, to date Bianca, he must first get her older sister Kate,\n'
                                    'a mean feminist, to date someone.\n', parse_mode='HTML')

@dp.message(F.photo)
async def photo(message: Message):
    print(message.photo[-1].file_id)

@dp.callback_query(F.data=='horror')
async def comedy_movie(call: CallbackQuery ):
    buttons = InlineKeyboardMarkup(
       inline_keyboard=[
           [InlineKeyboardButton(text='It (2017)', callback_data='it')],
           [InlineKeyboardButton(text='The Shining (1980)', callback_data='shine')],
           [InlineKeyboardButton(text='Hereditary (2018)', callback_data='here')],
           [InlineKeyboardButton(text='A Nightmare on Elm Street (1984)', callback_data='elm')]
       ]
   )
    await call.message.delete()
    await call.message.answer(f'Enjoy these movies', reply_markup=buttons)

@dp.callback_query(F.data=='sci-fi')
async def comedy_movie(call: CallbackQuery ):
    buttons = InlineKeyboardMarkup(
       inline_keyboard=[
           [InlineKeyboardButton(text='Interstellar (2014)', callback_data='inter')],
           [InlineKeyboardButton(text='Star Wars (1980)', callback_data='star')],
           [InlineKeyboardButton(text='The Matrix (1999)', callback_data='matrix')],
           [InlineKeyboardButton(text='Terminator: Judgment Day', callback_data='terminator')]
       ]
   )
    await call.message.delete()
    await call.message.answer(f'Enjoy these movies', reply_markup=buttons)

@dp.callback_query(F.data=='cartoon')
async def comedy_movie(call: CallbackQuery ):
    buttons = InlineKeyboardMarkup(
       inline_keyboard=[
           [InlineKeyboardButton(text='The Simpsons', callback_data='simps')],
           [InlineKeyboardButton(text='Gravity Falls ', callback_data='gravity')],
           [InlineKeyboardButton(text='Avatar: The Last Airbender', callback_data='avatar')],
           [InlineKeyboardButton(text='SpongeBob SquarePants', callback_data='sponge')]
       ]
   )
    await call.message.delete()
    await call.message.answer(f'Enjoy these movies', reply_markup=buttons)


@dp.message(F.text == "🔥 Top 3")
async def top_movies(message: Message):
  text = (
      "<b>🔥 My Top 3 Favourite Movies</b>\n\n"
      "1. <b>Inception</b> (2010) — <i>A mind-bending sci-fi thriller about"
      " dreams within dreams.</i>\n"
      "2. <b>Interstellar</b> (2014) — <i>An emotional journey across space"
      " and time to save humanity.</i>\n"
      "3. <b>The Grand Budapest Hotel</b> (2014) — <u>Witty, stylish, and"
      " visually unforgettable.</u>"
  )
  await message.answer(text, parse_mode='HTML')

@dp.message(F.text.lower().contains("help"))
async def show_help(message: Message):
  text = (
      "<b>What this bot can do:</b>\n\n"
      "• <b>🔥 Top 3</b> — See my 3 favourite movies\n"
      "• <b>✍️ Feedback</b> — Send feedback directly to the admin\n"
      "• <b>❓ Help</b> — Show this help menu\n"
      "• Type popcorn — Get a surprise sticker "
  )
  await message.answer(text, parse_mode='HTML')

@dp.message(F.sticker)
async def send_popcorn_sticker(message: Message):
  print(message.sticker.file_id)
#   await message.answer_sticker('')

@dp.message()
async def fallback_message(message: Message):
  await message.answer("I don't understand 🤷 Use the buttons.") 

async def main():
    print('Bot started!')
    await dp.start_polling(bot)

if __name__=='__main__':
    asyncio.run(main())