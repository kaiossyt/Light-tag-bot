
import discord

from discord.ext import commands
from discord import app_commands

from config import TOKEN

from database import (
    init_db,
    get_config,
    save_photon_config,
    get_photon_config
)

from modals import SetupModal

from tickets import ticket_channel_created

from views import (
    TicketDashboardView,
    TicketTypeView,
    CosmeticChoiceView
)

from photon import (
    get_photon_stats,
    PhotonAPIError
)


intents = discord.Intents.all()

bot = commands.Bot(
    command_prefix="!",
    intents=intents
)


# ==========================================
# BOT READY
# ==========================================

@bot.event
async def on_ready():

    await init_db()

    print(f"Online come {bot.user}")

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

    except Exception as error:

        print(
            f"Errore sincronizzazione comandi: {error}"
        )


# ==========================================
# SETUP COMMAND
# ==========================================

@bot.tree.command(
    name="setup",
    description="Configura il bot"
)
async def setup(
    interaction: discord.Interaction
):

    if interaction.guild is None:

        await interaction.response.send_message(
            "Questo comando può essere utilizzato solo in un server.",
            ephemeral=True
        )

        return

    if not interaction.user.guild_permissions.administrator:

        await interaction.response.send_message(
            "Non hai permessi.",
            ephemeral=True
        )

        return

    try:

        await interaction.response.send_modal(
            SetupModal()
        )

    except discord.NotFound:

        print(
            "Setup: interazione Discord scaduta."
        )

    except discord.HTTPException as error:

        print(
            f"Setup: errore Discord: {error}"
        )


# ==========================================
# TICKET PANEL COMMAND
# ==========================================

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
        description="""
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


# ==========================================
# PHOTON SETUP
# ==========================================

@bot.tree.command(
    name="photonsetup",
    description="Configura Photon Realtime"
)
@app_commands.describe(
    app_id="Photon Realtime Application ID",
    analytics_token="Photon Analytics API Authentication Token"
)
async def photonsetup(
    interaction: discord.Interaction,
    app_id: str,
    analytics_token: str
):

    if interaction.guild is None:

        await interaction.response.send_message(
            "Questo comando può essere usato solo in un server.",
            ephemeral=True
        )

        return

    if not interaction.user.guild_permissions.administrator:

        await interaction.response.send_message(
            "Non hai i permessi di amministratore.",
            ephemeral=True
        )

        return

    app_id = app_id.strip()
    analytics_token = analytics_token.strip()

    if not app_id or not analytics_token:

        await interaction.response.send_message(
            "App ID e Analytics Token sono obbligatori.",
            ephemeral=True
        )

        return

    await interaction.response.defer(
        ephemeral=True,
        thinking=True
    )

    try:

        await get_photon_stats(
            app_id,
            analytics_token
        )

        await save_photon_config(
            interaction.guild.id,
            app_id,
            analytics_token
        )

        embed = discord.Embed(
            title="Photon Realtime configurato",
            description=(
                "La configurazione Photon è stata salvata "
                "correttamente."
            ),
            color=discord.Color.green()
        )

        embed.add_field(
            name="Application ID",
            value=f"`{app_id}`",
            inline=False
        )

        embed.add_field(
            name="Stato",
            value="Configurazione verificata",
            inline=True
        )

        embed.add_field(
            name="Modalità",
            value="CCU globale",
            inline=True
        )

        embed.set_footer(
            text="Usa /players per visualizzare le statistiche."
        )

        await interaction.followup.send(
            embed=embed,
            ephemeral=True
        )

    except PhotonAPIError as error:

        await interaction.followup.send(
            f"❌ Configurazione Photon non riuscita:\n{error}",
            ephemeral=True
        )

    except Exception as error:

        print(
            f"Errore Photon Setup: {error}"
        )

        await interaction.followup.send(
            "Si è verificato un errore durante la configurazione.",
            ephemeral=True
        )


# ==========================================
# PHOTON PLAYERS COMMAND
# ==========================================

@bot.tree.command(
    name="players",
    description="Mostra i giocatori online su Photon"
)
async def players(
    interaction: discord.Interaction
):

    if interaction.guild is None:

        await interaction.response.send_message(
            "Questo comando può essere usato solo in un server.",
            ephemeral=True
        )

        return

    config = await get_photon_config(
        interaction.guild.id
    )

    if not config:

        await interaction.response.send_message(
            "Photon non è ancora configurato. "
            "Un amministratore deve eseguire /photonsetup.",
            ephemeral=True
        )

        return

    app_id, analytics_token = config

    await interaction.response.defer(
        thinking=True
    )

    try:

        stats = await get_photon_stats(
            app_id,
            analytics_token
        )

        embed = discord.Embed(
            title="🎮 Photon Realtime",
            description="Statistiche globali dei giocatori online.",
            color=discord.Color.green()
        )

        embed.add_field(
            name="👥 Players Online",
            value=f"**{stats['total']:,}**",
            inline=False
        )

        embed.add_field(
            name="🌍 Regioni",
            value=str(len(stats["regions"])),
            inline=True
        )

        embed.add_field(
            name="📡 Provider",
            value="Photon Realtime",
            inline=True
        )

        region_text = "\n".join(
            f"🟢 **{region}** — {count:,} players"
            for region, count in sorted(
                stats["regions"].items()
            )
        )

        embed.add_field(
            name="Regional Statistics",
            value=region_text[:1024] or "Nessun dato disponibile",
            inline=False
        )

        updated = stats["updated_at"].strftime(
            "%d/%m/%Y %H:%M:%S UTC"
        )

        embed.set_footer(
            text=f"Ultimo aggiornamento: {updated}"
        )

        await interaction.followup.send(
            embed=embed
        )

    except PhotonAPIError as error:

        await interaction.followup.send(
            f"❌ Errore Photon:\n{error}",
            ephemeral=True
        )

    except Exception as error:

        print(
            f"Errore Players: {error}"
        )

        await interaction.followup.send(
            "Errore durante il recupero delle statistiche.",
            ephemeral=True
        )


# ==========================================
# CHANNEL EVENT
# ==========================================

@bot.event
async def on_guild_channel_create(channel):

    await ticket_channel_created(
        channel
    )


# ==========================================
# PING COMMAND
# ==========================================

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


# ==========================================
# START BOT
# ==========================================

bot.run(TOKEN)
