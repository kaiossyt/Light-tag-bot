import discord
from discord.ext import commands

from config import TOKEN
from database import init_db


intents = discord.Intents.all()


bot = commands.Bot(
    command_prefix="!",
    intents=intents
)


@bot.event
async def on_ready():

    await init_db()

    print(
        f"Online come {bot.user}"
    )

    try:

        synced = await bot.tree.sync()

        print(
            f"{len(synced)} comandi caricati"
        )

    except Exception as e:
        print(e)



@bot.tree.command(
    name="ping",
    description="Test bot"
)
async def ping(interaction):

    await interaction.response.send_message(
        "Pong!"
    )



bot.run(TOKEN)
