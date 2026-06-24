import discord
from discord.ext import commands
import os

# ✅ هذا السطر هو الحل - يخلي البوت يشتغل من نفس مجلد bot.py
os.chdir(os.path.dirname(os.path.abspath(__file__)))

intents = discord.Intents.default()
intents.message_content = True
intents.members = True

bot = commands.Bot(command_prefix='!', intents=intents)

async def load_cogs():
    if not os.path.exists("cogs"):
        os.makedirs("cogs")
    for filename in os.listdir("cogs"):
        if filename.endswith(".py"):
            try:
                await bot.load_extension(f"cogs.{filename[:-3]}")
                print(f"✅ تم تحميل: {filename}")
            except Exception as e:
                print(f"❌ خطأ في {filename}: {e}")

@bot.event
async def on_ready():
    print(f"✅ البوت شغال: {bot.user}")
    await bot.change_presence(activity=discord.Game(name="ألعاب السيرفر 🎮"))
    await load_cogs()

if name == "__main__":
    TOKEN = os.getenv("TOKEN")
    if not TOKEN:
        print("❌ ضع التوكن في Environment Variables")
    else:
        bot.run(TOKEN)