import discord,json,requests
from discord.ext import commands

def memes_():
    memes=requests.get("https://meme-api.com/gimme")
    json_data=json.loads(memes.text)
    return json_data["url"]


intents=discord.Intents.default()
intents.message_content=True
bot=commands.Bot(command_prefix="!",intents=intents,case_insensitive=True, strip_after_prefix=True)

@bot.event
async def on_ready():
    print(f"logged in as {bot.user}")

@bot.event
async def on_message(message):
    if message.author==bot.user:
        return
    await bot.process_commands(message)

@bot.command(name='meme')
async def meme_ (ctx):
    await ctx.send(memes_())

bot.run("")
