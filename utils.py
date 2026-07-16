import discord

from database import get_config



async def is_staff(member):

    config = await get_config()


    if not config:
        return False


    staff_role = int(
        config[5]
    )

    owner_role = int(
        config[6]
    )


    roles = [
        role.id
        for role in member.roles
    ]


    return (
        staff_role in roles
        or owner_role in roles
        or member.guild_permissions.administrator
    )




def create_embed(title, description):

    embed = discord.Embed(
        title=title,
        description=description
    )

    return embed
