import discord
from discord.ext import commands
import os

TOKEN = os.getenv("TOKEN")

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    await bot.tree.sync()
    print(f"Zalogowano jako {bot.user}")

@bot.command()
async def panda(ctx):
    await ctx.send("🌿 Piękny dzisiaj bambusowy dzień!")

bot.run(TOKEN)