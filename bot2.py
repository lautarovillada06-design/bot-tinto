import discord
from discord.ext import commands
from psw import gen_pass
intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix='/', intents=intents)

@bot.event
async def on_ready():
    print(f'We have logged in as {bot.user}')

@bot.command()
async def hello(ctx):
    await ctx.send(f'Hola, soy un bot {bot.user}!')

@bot.command()
async def heh(ctx, count_heh = 5):
    await ctx.send("he" * count_heh)

@bot.command()
async def tarea(ctx):
    await ctx.send(f'okey')
@bot.command()
async def palabra(ctx,l=12):
    await ctx.send(f'tu contraseña es{gen_pass(l)}')
bot.run()