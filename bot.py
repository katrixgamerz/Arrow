
import os
from datetime import timedelta

import discord
from discord.ext import commands
from discord import app_commands
from dotenv import load_dotenv


# ==========================
# LOAD BOT TOKEN
# ==========================

load_dotenv()
TOKEN = os.getenv("DISCORD_TOKEN")

if not TOKEN:
    raise RuntimeError(
        "Bot token not found! Check your .env file."
    )


# ==========================
# BOT SETTINGS
# ==========================

intents = discord.Intents.default()
intents.message_content = True


class MyBot(commands.Bot):

    async def setup_hook(self):
        await self.tree.sync()
        print("Slash commands synchronized!")


bot = MyBot(
    command_prefix="!",
    intents=intents
)


# ==========================
# BOT STARTUP
# ==========================
@bot.event
async def on_message(message):
    if message.author.bot:
        return

    print(f"Message received: {message.content}")

    await bot.process_commands(message)
@bot.event
async def on_ready():
    print("--------------------------------")
    print(f"Bot online: {bot.user}")
    print(f"Bot ID: {bot.user.id}")
    print("Prefix: !")
    print("Slash commands enabled!")
    print("--------------------------------")


# ==========================
# SAY COMMAND
# ==========================

@bot.hybrid_command(
    name="say",
    description="Make the bot send a message"
)
@commands.guild_only()
@commands.has_permissions(manage_messages=True)
async def say(ctx, *, message: str):

    await ctx.send(
        message,
        allowed_mentions=discord.AllowedMentions.none()
    )


# ==========================
# WARN COMMAND
# ==========================

@bot.hybrid_command(
    name="warn",
    description="Warn a server member"
)
@commands.guild_only()
@commands.has_permissions(moderate_members=True)
async def warn(
    ctx,
    member: discord.Member,
    *,
    reason: str = "No reason provided"
):

    if member == ctx.author:
        await ctx.send("You cannot warn yourself.")
        return

    if member == bot.user:
        await ctx.send("You cannot warn the bot.")
        return

    await ctx.send(
        f"⚠️ {member.mention} has received a warning.\n"
        f"Reason: {reason}"
    )


# ==========================
# TIMEOUT COMMAND
# ==========================

@bot.hybrid_command(
    name="timeout",
    description="Timeout a server member"
)
@commands.guild_only()
@commands.has_permissions(moderate_members=True)
@commands.bot_has_permissions(moderate_members=True)
async def timeout(
    ctx,
    member: discord.Member,
    minutes: int,
    *,
    reason: str = "No reason provided"
):

    if member == ctx.author or member == bot.user:
        await ctx.send("You cannot timeout this member.")
        return

    if minutes < 1 or minutes > 40320:
        await ctx.send(
            "Duration must be between 1 and 40320 minutes."
        )
        return

    await member.timeout(
        timedelta(minutes=minutes),
        reason=reason
    )

    await ctx.send(
        f"⏳ {member.mention} timed out for {minutes} minutes.\n"
        f"Reason: {reason}"
    )


# ==========================
# REMOVE TIMEOUT COMMAND
# ==========================

@bot.hybrid_command(
    name="untimeout",
    description="Remove a member timeout"
)
@commands.guild_only()
@commands.has_permissions(moderate_members=True)
@commands.bot_has_permissions(moderate_members=True)
async def untimeout(ctx, member: discord.Member):

    if member == bot.user:
        await ctx.send("Invalid member.")
        return

    await member.timeout(
        None,
        reason=f"Timeout removed by {ctx.author}"
    )

    await ctx.send(
        f"✅ Timeout removed for {member.mention}."
    )


# ==========================
# HELP COMMAND
# ==========================

@bot.hybrid_command(
    name="helpbot",
    description="Show bot commands"
)
async def helpbot(ctx):

    embed = discord.Embed(
        title="My Bot - Commands",
        description="Prefix: ! | Slash: /",
        color=discord.Color.blue()
    )

    embed.add_field(
        name="General Commands",
        value=(
            "`!say hello` or `/say`\n"
            "`!helpbot` or `/helpbot`"
        ),
        inline=False
    )

    embed.add_field(
        name="Moderation Commands",
        value=(
            "`!warn @member reason` or `/warn`\n"
            "`!timeout @member 10 reason` or `/timeout`\n"
            "`!untimeout @member` or `/untimeout`"
        ),
        inline=False
    )

    await ctx.send(embed=embed)


# ==========================
# PREFIX COMMAND ERRORS
# ==========================

@bot.event
async def on_command_error(ctx, error):

    if isinstance(error, commands.CommandNotFound):
        return

    if isinstance(error, commands.MissingPermissions):
        message = "❌ You don't have permission."

    elif isinstance(error, commands.BotMissingPermissions):
        message = "❌ The bot needs more permissions."

    elif isinstance(error, commands.MissingRequiredArgument):
        message = "❌ You're missing a command argument."

    elif isinstance(error, commands.MemberNotFound):
        message = "❌ Member not found."

    elif isinstance(error, commands.BadArgument):
        message = "❌ Invalid command argument."

    else:
        print(f"Prefix error: {error}")
        message = "❌ Something went wrong."

    await ctx.send(message)


# ==========================
# SLASH COMMAND ERRORS
# ==========================

@bot.tree.error
async def slash_error(interaction, error):

    if isinstance(error, app_commands.MissingPermissions):
        message = "❌ You don't have permission."

    elif isinstance(error, app_commands.BotMissingPermissions):
        message = "❌ The bot needs more permissions."

    else:
        print(f"Slash error: {error}")
        message = "❌ Something went wrong."

    if interaction.response.is_done():
        await interaction.followup.send(
            message,
            ephemeral=True
        )
    else:
        await interaction.response.send_message(
            message,
            ephemeral=True
        )


# ==========================
# START BOT
# ==========================

bot.run(TOKEN)
