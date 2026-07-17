import discord

from database import get_config
from views import TicketTypeView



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



    # controlla se il canale è nella categoria ticket

    if channel.category_id != ticket_category:
        return



    embed = discord.Embed(
        title="Ticket Support",
        description=
        """
Perché hai creato questo ticket?

Seleziona una delle opzioni:
        
🛠 Supporto
👮 Helper/Staff Application
🎨 Creator Cosmetic
        """
    )


    await channel.send(
        embed=embed,
        view=TicketTypeView()
    )
