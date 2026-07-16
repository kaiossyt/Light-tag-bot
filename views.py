import discord

from modals import (
    StaffApplicationModal,
    CosmeticModal
)

from playfab import add_cosmetic
from utils import is_staff



class TicketTypeView(discord.ui.View):

    def __init__(self):
        super().__init__(timeout=None)


    @discord.ui.select(
        custom_id="ticket_type_select",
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
        interaction,
        select
    ):

        scelta = select.values[0]


        if scelta == "support":

            await interaction.response.send_message(
                "Uno staff arriverà presto.",
                ephemeral=True
            )


        elif scelta == "staff":

            await interaction.response.send_modal(
                StaffApplicationModal()
            )


        elif scelta == "creator":

            await interaction.response.send_message(
                "Scegli il cosmetic:",
                view=CosmeticChoiceView(),
                ephemeral=True
            )




class CosmeticChoiceView(discord.ui.View):

    def __init__(self):
        super().__init__(timeout=None)


    @discord.ui.button(
        label="AA Badge",
        style=discord.ButtonStyle.primary,
        custom_id="cosmetic_aa"
    )
    async def aa(
        self,
        interaction,
        button
    ):

        await interaction.response.send_modal(
            CosmeticModal("AA Badge")
        )



    @discord.ui.button(
        label="Finger Painter",
        style=discord.ButtonStyle.primary,
        custom_id="cosmetic_finger"
    )
    async def finger(
        self,
        interaction,
        button
    ):

        await interaction.response.send_modal(
            CosmeticModal("Finger Painter")
        )



    @discord.ui.button(
        label="Illustrator",
        style=discord.ButtonStyle.primary,
        custom_id="cosmetic_illustrator"
    )
    async def illustrator(
        self,
        interaction,
        button
    ):

        await interaction.response.send_modal(
            CosmeticModal("Illustrator")
        )





class TicketDashboardView(discord.ui.View):

    def __init__(self):
        super().__init__(timeout=None)


    @discord.ui.button(
        label="Apri Ticket",
        style=discord.ButtonStyle.success,
        custom_id="open_ticket_button"
    )
    async def open_ticket(
        self,
        interaction,
        button
    ):

        await interaction.response.send_message(
            "Scegli il motivo del ticket:",
            view=TicketTypeView(),
            ephemeral=True
        )






class CosmeticApproveView(discord.ui.View):

    def __init__(
        self,
        user_id,
        cosmetic
    ):

        super().__init__(timeout=None)

        self.user_id = user_id
        self.cosmetic = cosmetic



    @discord.ui.button(
        label="Approva",
        style=discord.ButtonStyle.success,
        custom_id="approve_cosmetic"
    )
    async def approve(
        self,
        interaction,
        button
    ):

        if not await is_staff(interaction.user):

            await interaction.response.send_message(
                "Non hai permessi.",
                ephemeral=True
            )

            return



        result = await add_cosmetic(
            self.user_id,
            self.cosmetic
        )


        user = interaction.guild.get_member(
            int(self.user_id)
        )


        if result:

            if user:

                await user.send(
                    f"La tua richiesta per {self.cosmetic} è stata approvata."
                )


            await interaction.response.send_message(
                "Cosmetico assegnato."
            )


        else:

            await interaction.response.send_message(
                "Errore PlayFab."
            )





    @discord.ui.button(
        label="Rifiuta",
        style=discord.ButtonStyle.danger,
        custom_id="deny_cosmetic"
    )
    async def deny(
        self,
        interaction,
        button
    ):


        if not await is_staff(interaction.user):

            await interaction.response.send_message(
                "Non hai permessi.",
                ephemeral=True
            )

            return



        user = interaction.guild.get_member(
            int(self.user_id)
        )


        if user:

            await user.send(
                f"La tua richiesta per {self.cosmetic} è stata rifiutata perché non possiede i requisiti."
            )


        await interaction.response.send_message(
            "Richiesta rifiutata."
            )
