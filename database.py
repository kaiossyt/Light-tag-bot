
import os
import aiosqlite

DATABASE = "data/database.db"


async def init_db():
    os.makedirs(os.path.dirname(DATABASE), exist_ok=True)

    async with aiosqlite.connect(DATABASE) as db:

        await db.execute("""
        CREATE TABLE IF NOT EXISTS config(
            id INTEGER PRIMARY KEY,
            title_id TEXT,
            secret_key TEXT,
            ticket_channel TEXT,
            ticket_category TEXT,
            staff_role TEXT,
            owner_role TEXT
        )
        """)

        await db.execute("""
        CREATE TABLE IF NOT EXISTS tickets(
            user_id TEXT,
            channel_id TEXT
        )
        """)

        await db.execute("""
        CREATE TABLE IF NOT EXISTS photon_config(
            guild_id TEXT PRIMARY KEY,
            app_id TEXT NOT NULL,
            analytics_token TEXT NOT NULL
        )
        """)

        await db.commit()


async def save_config(
    title_id,
    secret_key,
    ticket_channel,
    ticket_category,
    staff_role,
    owner_role
):

    async with aiosqlite.connect(DATABASE) as db:

        await db.execute(
            "DELETE FROM config"
        )

        await db.execute("""
        INSERT INTO config
        VALUES(1,?,?,?,?,?,?)
        """,
        (
            title_id,
            secret_key,
            ticket_channel,
            ticket_category,
            staff_role,
            owner_role
        ))

        await db.commit()


async def get_config():

    async with aiosqlite.connect(DATABASE) as db:

        cursor = await db.execute(
            "SELECT * FROM config WHERE id=1"
        )

        return await cursor.fetchone()


async def add_ticket(user_id, channel_id):

    async with aiosqlite.connect(DATABASE) as db:

        await db.execute("""
        INSERT INTO tickets VALUES (?,?)
        """,
        (
            user_id,
            channel_id
        ))

        await db.commit()


async def get_ticket(user_id):

    async with aiosqlite.connect(DATABASE) as db:

        cursor = await db.execute("""
        SELECT channel_id FROM tickets
        WHERE user_id=?
        """,
        (user_id,))

        return await cursor.fetchone()


# ==========================================
# PHOTON REALTIME CONFIGURATION
# ==========================================

async def save_photon_config(
    guild_id,
    app_id,
    analytics_token
):

    async with aiosqlite.connect(DATABASE) as db:

        await db.execute("""
        INSERT INTO photon_config (
            guild_id,
            app_id,
            analytics_token
        )
        VALUES (?, ?, ?)

        ON CONFLICT(guild_id)
        DO UPDATE SET
            app_id = excluded.app_id,
            analytics_token = excluded.analytics_token
        """,
        (
            str(guild_id),
            app_id,
            analytics_token
        ))

        await db.commit()


async def get_photon_config(guild_id):

    async with aiosqlite.connect(DATABASE) as db:

        cursor = await db.execute("""
        SELECT app_id, analytics_token
        FROM photon_config
        WHERE guild_id = ?
        """,
        (str(guild_id),))

        return await cursor.fetchone()


async def delete_photon_config(guild_id):

    async with aiosqlite.connect(DATABASE) as db:

        await db.execute("""
        DELETE FROM photon_config
        WHERE guild_id = ?
        """,
        (str(guild_id),))

        await db.commit()
