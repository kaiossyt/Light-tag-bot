import discord
from discord.ext import commands

from config import TOKEN
from database import init_db

from tickets import ticket_channel_created

from views import (
    TicketDashboardView,
    TicketTypeView,
    CosmeticChoiceView,
    CosmeticApproveView
)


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


    # View persistenti
    bot.add_view(
        TicketDashboardView()
    )

    bot.add_view(
        TicketTypeView()
    )

    bot.add_view(
        CosmeticChoiceView()
    )


    try:

        synced = await bot.tree.sync()

        print(
            f"Comandi sincronizzati: {len(synced)}"
        )

    except Exception as e:

        print(
            f"Errore sincronizzazione: {e}"
        )



@bot.event
async def on_guild_channel_create(channel):

    await ticket_channel_created(
        channel
    )



@bot.tree.command(
    name="ping",
    description="Controlla il bot"
)
async def ping(
    interaction: discord.Interaction
):

    await interaction.response.send_message(
        "Pong!"
    )



bot.run(
    TOKEN
)
