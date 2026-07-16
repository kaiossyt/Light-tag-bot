import discord

from modals import (
    StaffApplicationModal,
    CosmeticModal
)

from playfab import add_cosmetic

from utils import is_staff


class TicketTypeView(discord.ui.View):

    def __init__(self):
        super().__init__(
            timeout=None
        )


    @discord.ui.select(
        placeholder="Scegli il motivo del ticket",
        options=[
            discord.SelectOption(
                label="Supporto",
                value="support"
            ),

            discord.SelectOption(
                label="Helper/Staff Application",
                value="staff"
            ),

            discord.SelectOption(
                label="Creator Cosmetic",
                value="creator"
            )
        ]
    )
    async def select_callback(
        self,
        interaction: discord.Interaction,
        select: discord.ui.Select
    ):


        scelta = select.values[0]


        if scelta == "staff":

            await interaction.response.send_modal(
                StaffApplicationModal()
            )


        elif scelta == "creator":

            view = CosmeticChoiceView()

            await interaction.response.send_message(
                "Scegli il badge richiesto",
                view=view,
                ephemeral=True
            )


        else:

            await interaction.response.send_message(
                "Uno staff arriverà presto",
                ephemeral=True
            )




class CosmeticChoiceView(discord.ui.View):

    def __init__(self):
        super().__init__(
            timeout=60
        )


    @discord.ui.button(
        label="AA Badge",
        style=discord.ButtonStyle.primary
    )
    async def aa(
        self,
        interaction,
        button
    ):

        await interaction.response.send_modal(
            CosmeticModal(
                "AA Badge"
            )
        )



    @discord.ui.button(
        label="Finger Painter",
        style=discord.ButtonStyle.primary
    )
    async def finger(
        self,
        interaction,
        button
    ):

        await interaction.response.send_modal(
            CosmeticModal(
                "Finger Painter"
            )
        )


    @discord.ui.button(
        label="Illustrator",
        style=discord.ButtonStyle.primary
    )
    async def illustrator(
        self,
        interaction,
        button
    ):

        await interaction.response.send_modal(
            CosmeticModal(
                "Illustrator"
            )
        )





class TicketDashboardView(discord.ui.View):

    def __init__(self):
        super().__init__(
            timeout=None
        )


    @discord.ui.button(
        label="Apri Ticket",
        style=discord.ButtonStyle.green
    )
    async def open_ticket(
        self,
        interaction,
        button
    ):

        await interaction.response.send_message(
            "Scegli il motivo",
            view=TicketTypeView(),
            ephemeral=True
        )




class CosmeticApproveView(discord.ui.View):

    def __init__(self, user_id, cosmetic):
        super().__init__(
            timeout=None
        )

        self.user_id = user_id
        self.cosmetic = cosmetic



    @discord.ui.button(
        label="Approva",
        style=discord.ButtonStyle.green
    )
    async def approve(
        self,
        interaction,
        button
    ):

        if not await is_staff(interaction.user):
            return await interaction.response.send_message(
                "Non hai permessi",
                ephemeral=True
            )


        await add_cosmetic(
            self.user_id,
            self.cosmetic
        )


        await interaction.response.send_message(
            "Cosmetico assegnato"
        )




    @discord.ui.button(
        label="Rifiuta",
        style=discord.ButtonStyle.red
    )
    async def deny(
        self,
        interaction,
        button
    ):

        if not await is_staff(interaction.user):
            return await interaction.response.send_message(
                "Non hai permessi",
                ephemeral=True
            )


        await interaction.response.send_message(
            "Richiesta rifiutata"
      )
