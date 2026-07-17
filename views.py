import discord

from playfab import add_cosmetic
from utils import is_staff
from database import get_config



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
        interaction: discord.Interaction,
        select: discord.ui.Select
    ):

        scelta = select.values[0]


        if scelta == "support":

            config = await get_config()


            if config:

                staff_role_id = config[5]

                role = interaction.guild.get_role(
                    int(staff_role_id)
                )


                if role:

                    await interaction.response.send_message(
                        f"{role.mention} nuova richiesta di supporto.",
                        allowed_mentions=discord.AllowedMentions(
                            roles=True
                        )
                    )

                else:

                    await interaction.response.send_message(
                        "Ruolo staff non trovato.",
                        ephemeral=True
                    )

            else:

                await interaction.response.send_message(
                    "Configurazione mancante.",
                    ephemeral=True
                )



        elif scelta == "staff":

            from modals import StaffApplicationModal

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
        interaction: discord.Interaction,
        button: discord.ui.Button
    ):

        from modals import CosmeticModal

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
        interaction: discord.Interaction,
        button: discord.ui.Button
    ):

        from modals import CosmeticModal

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
        interaction: discord.Interaction,
        button: discord.ui.Button
    ):

        from modals import CosmeticModal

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
        interaction: discord.Interaction,
        button: discord.ui.Button
    ):

        await interaction.response.send_message(
            "Perché hai creato questo ticket?",
            view=TicketTypeView(),
            ephemeral=True
        )





class CosmeticApproveView(discord.ui.View):

    def __init__(
        self,
        playfab_id,
        cosmetic
    ):

        super().__init__(timeout=None)

        self.playfab_id = playfab_id
        self.cosmetic = cosmetic



    @discord.ui.button(
        label="Approva",
        style=discord.ButtonStyle.success,
        custom_id="approve_cosmetic"
    )
    async def approve(
        self,
        interaction: discord.Interaction,
        button: discord.ui.Button
    ):

        if not await is_staff(interaction.user):

            await interaction.response.send_message(
                "Non hai permessi.",
                ephemeral=True
            )

            return


        success = await add_cosmetic(
            self.playfab_id,
            self.cosmetic
        )


        if success:

            await interaction.response.send_message(
                "Cosmetico assegnato."
            )

        else:

            await interaction.response.send_message(
                "Errore durante assegnazione PlayFab."
            )



    @discord.ui.button(
        label="Rifiuta",
        style=discord.ButtonStyle.danger,
        custom_id="deny_cosmetic"
    )
    async def deny(
        self,
        interaction: discord.Interaction,
        button: discord.ui.Button
    ):

        if not await is_staff(interaction.user):

            await interaction.response.send_message(
                "Non hai permessi.",
                ephemeral=True
            )

            return


        await interaction.response.send_message(
            "Richiesta rifiutata."
        )
