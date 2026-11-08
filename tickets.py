import discord

from database import get_config
from views import TicketDashboardView


async def ticket_channel_created(
    channel: discord.TextChannel
):

    config = await get_config()

    if not config:
        return

    try:
        ticket_category = int(
            config[4]
        )

    except:
        return

    if channel.category_id != ticket_category:
        return

    embed = discord.Embed(
        title="Ticket Support",
        description=
        """
Perché hai creato questo ticket?

Clicca il pulsante qui sotto per aprire il ticket.
        """
    )

    await channel.send(
        embed=embed,
        view=TicketDashboardView()
    )
