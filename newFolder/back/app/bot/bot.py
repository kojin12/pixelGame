from aiogram import Bot, Dispatcher, types
from aiogram.utils import executor
from models.user import User

with open("TOKEN.txt", "r", encoding="utf-8") as f:
    token = f.read().strip()
    
    
TOKEN = token


bot = Bot(token=TOKEN)
dp = Dispatcher(bot)


@dp.message_handler(commands=["start"])
async def createUser(message: types.Message):
    userID = message.from_user.id
    userName = message.from_user.username or message.from_user.first_name
    
    newUser = User(userID=userID, userName=userName)
    resp = await newUser.addUser()
    
    if resp["status"] == "ok":
        await message.answer(f"User created! Hello {userName}")
    else:
        await message.answer("Error, you already have an account")
        
if __name__ == "__main__":
    executor.start_polling(dp, skip_updates=True)
