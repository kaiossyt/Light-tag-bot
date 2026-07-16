import discord

from database import get_config
from views import TicketTypeView


async def ticket_channel_created(channel):

    config = await get_config()

    if not config:
        return


    ticket_category = int(config[4])


    if channel.category_id != ticket_category:
        return


    await channel.send(
        "Perché hai creato questo ticket?\n\n"
        "Scegli una categoria:",
        view=TicketTypeView()
    )
