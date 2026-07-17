import discord

from database import save_config
from playfab import check_player


class SetupModal(discord.ui.Modal, title="Bot Setup"):

    title_id = discord.ui.TextInput(label="PlayFab Title ID")

    secret_key = discord.ui.TextInput(
        label="PlayFab Secret Key",
        style=discord.TextStyle.paragraph
    )

    ticket_channel = discord.ui.TextInput(
        label="Ticket Dashboard Channel ID"
    )

    ticket_category = discord.ui.TextInput(
        label="Ticket Category ID"
    )

    staff_role = discord.ui.TextInput(
        label="Staff Role ID"
    )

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

    light_tag = discord.ui.TextInput(
        label="Light Tag"
    )

    playfab = discord.ui.TextInput(
        label="PlayFab ID"
    )

    age = discord.ui.TextInput(
        label="Età"
    )

    rules = discord.ui.TextInput(
        label="Quanto conosci le regole? (1-10)"
    )

    reason = discord.ui.TextInput(
        label="Perché vuoi entrare nello staff?",
        style=discord.TextStyle.paragraph
    )

    async def on_submit(self, interaction: discord.Interaction):

        embed = discord.Embed(
            title="📋 Nuova Staff Application",
            color=discord.Color.blue()
        )

        embed.add_field(
            name="Utente Discord",
            value=f"{interaction.user.mention}\n`{interaction.user.id}`",
            inline=False
        )

        embed.add_field(
            name="Light Tag",
            value=self.light_tag.value,
            inline=False
        )

        embed.add_field(
            name="PlayFab ID",
            value=self.playfab.value,
            inline=False
        )

        embed.add_field(
            name="Età",
            value=self.age.value,
            inline=True
        )

        embed.add_field(
            name="Conoscenza Regole",
            value=f"{self.rules.value}/10",
            inline=True
        )

        embed.add_field(
            name="Motivazione",
            value=self.reason.value,
            inline=False
        )

        await interaction.channel.send(embed=embed)

        await interaction.response.send_message(
            "✅ Application inviata correttamente.",
            ephemeral=True
        )


class CosmeticModal(discord.ui.Modal):

    def __init__(self, cosmetic):

        self.cosmetic = cosmetic

        super().__init__(
            title=f"Richiesta {cosmetic}"
        )

    playfab = discord.ui.TextInput(
        label="PlayFab ID"
    )

    channel = discord.ui.TextInput(
        label="Link TikTok/YouTube"
    )

    video = discord.ui.TextInput(
        label="Link video del gioco"
    )

    async def on_submit(self, interaction: discord.Interaction):

        valid = await check_player(
            self.playfab.value
        )

        if not valid:

            await interaction.response.send_message(
                "❌ PlayFab ID non valido.",
                ephemeral=True
            )

            return

        from views import CosmeticApproveView

        embed = discord.Embed(
            title="🎨 Creator Cosmetic Request",
            color=discord.Color.orange()
        )

        embed.add_field(
            name="Utente",
            value=f"{interaction.user.mention}\n`{interaction.user.id}`",
            inline=False
        )

        embed.add_field(
            name="Cosmetico",
            value=self.cosmetic,
            inline=False
        )

        embed.add_field(
            name="PlayFab ID",
            value=self.playfab.value,
            inline=False
        )

        embed.add_field(
            name="Canale",
            value=self.channel.value,
            inline=False
        )

        embed.add_field(
            name="Video",
            value=self.video.value,
            inline=False
        )

        await interaction.channel.send(
            embed=embed,
            view=CosmeticApproveView(
                self.playfab.value,
                self.cosmetic
            )
        )

        await interaction.response.send_message(
            "✅ Richiesta inviata.",
            ephemeral=True
        )
