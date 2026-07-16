import discord
from discord.ext import commands

from config import TOKEN
from database import init_db, get_config

from modals import SetupModal
from tickets import ticket_channel_created

from views import (
    TicketDashboardView,
    TicketTypeView,
    CosmeticChoiceView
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
            f"Comandi caricati: {len(synced)}"
        )

    except Exception as e:

        print(
            e
        )




@bot.tree.command(
    name="setup",
    description="Configura il bot"
)
async def setup(
    interaction: discord.Interaction
):

    if not interaction.user.guild_permissions.administrator:

        await interaction.response.send_message(
            "Non hai permessi.",
            ephemeral=True
        )

        return



    await interaction.response.send_modal(
        SetupModal()
    )





@bot.tree.command(
    name="ticketpanel",
    description="Invia il pannello ticket"
)
async def ticketpanel(
    interaction: discord.Interaction
):


    config = await get_config()


    if not config:

        await interaction.response.send_message(
            "Prima fai /setup.",
            ephemeral=True
        )

        return



    channel_id = int(
        config[3]
    )


    channel = bot.get_channel(
        channel_id
    )


    if not channel:

        await interaction.response.send_message(
            "Canale non trovato.",
            ephemeral=True
        )

        return



    embed = discord.Embed(
        title="Support Ticket",
        description=
        """
Apri un ticket scegliendo il motivo.

🛠 Supporto
👮 Staff Application
🎨 Creator Cosmetic
        """
    )


    await channel.send(
        embed=embed,
        view=TicketDashboardView()
    )


    await interaction.response.send_message(
        "Dashboard inviata.",
        ephemeral=True
    )






@bot.event
async def on_guild_channel_create(channel):

    await ticket_channel_created(
        channel
    )





@bot.tree.command(
    name="ping",
    description="Test bot"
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
