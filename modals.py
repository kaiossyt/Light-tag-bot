import discord

from database import save_config
from playfab import check_player


class SetupModal(discord.ui.Modal, title="Bot Setup"):

    title_id = discord.ui.TextInput(label="PlayFab Title ID")
    secret_key = discord.ui.TextInput(
        label="PlayFab Secret Key",
        style=discord.TextStyle.paragraph
    )
    ticket_channel = discord.ui.TextInput(label="Ticket Dashboard Channel ID")
    ticket_category = discord.ui.TextInput(label="Ticket Category ID")
    staff_role = discord.ui.TextInput(label="Staff Role ID")

    async def on_submit(self, interaction: discord.Interaction):

        await save_config(
            self.title_id.value,
            self.secret_key.value,
            self.ticket_channel.value,
            self.ticket_category.value,
            self.staff_role.value,
            str(interaction.guild.owner_id)
        )

        await interaction.response.send_message(
            "Configurazione salvata.",
            ephemeral=True
        )


class StaffApplicationModal(discord.ui.Modal, title="Staff Application"):

    name = discord.ui.TextInput(label="Nome")
    light_tag = discord.ui.TextInput(label="Light Tag")
    playfab = discord.ui.TextInput(label="PlayFab ID")
    discord_name = discord.ui.TextInput(label="Nome Discord")
    age = discord.ui.TextInput(label="Età")
    rules = discord.ui.TextInput(label="Conoscenza regole 1/10")
    reason = discord.ui.TextInput(
        label="Perché vuoi entrare nello staff?",
        style=discord.TextStyle.paragraph
    )

    async def on_submit(self, interaction: discord.Interaction):

        embed = discord.Embed(title="Nuova Staff Application")

        embed.add_field(name="Nome", value=self.name.value, inline=False)
        embed.add_field(name="Light Tag", value=self.light_tag.value, inline=False)
        embed.add_field(name="PlayFab", value=self.playfab.value, inline=False)
        embed.add_field(name="Discord", value=self.discord_name.value, inline=False)
        embed.add_field(name="Età", value=self.age.value, inline=False)
        embed.add_field(name="Regole", value=self.rules.value, inline=False)
        embed.add_field(name="Motivazione", value=self.reason.value, inline=False)

        await interaction.channel.send(embed=embed)

        await interaction.response.send_message(
            "Application inviata.",
            ephemeral=True
        )


class CosmeticModal(discord.ui.Modal):

    def __init__(self, cosmetic):

        self.cosmetic = cosmetic
        super().__init__(title=f"Richiesta {cosmetic}")

    playfab = discord.ui.TextInput(label="PlayFab ID")
    channel = discord.ui.TextInput(label="Link TikTok/YouTube")
    video = discord.ui.TextInput(label="Link video del gioco")

    async def on_submit(self, interaction: discord.Interaction):

        valid = await check_player(self.playfab.value)

        if not valid:

            await interaction.response.send_message(
                "PlayFab ID non valido.",
                ephemeral=True
            )

            return

        # IMPORT QUI, NON SOPRA
        from views import CosmeticApproveView

        embed = discord.Embed(
            title="Creator Cosmetic Request"
        )

        embed.add_field(name="Cosmetico", value=self.cosmetic, inline=False)
        embed.add_field(name="PlayFab ID", value=self.playfab.value, inline=False)
        embed.add_field(name="Canale", value=self.channel.value, inline=False)
        embed.add_field(name="Video", value=self.video.value, inline=False)

        await interaction.channel.send(
            embed=embed,
            view=CosmeticApproveView(
                self.playfab.value,
                self.cosmetic
            )
        )

        await interaction.response.send_message(
            "Richiesta inviata.",
            ephemeral=True
        )
