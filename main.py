
import os
import discord
from discord import app_commands
from discord.ext import commands

TOKEN = os.getenv("DISCORD_TOKEN")

intents = discord.Intents.default()
intents.members = True

bot = commands.Bot(
    command_prefix="!",
    intents=intents
)

@bot.event
async def on_ready():
    await bot.tree.sync()
    print(f"ONLINE: {bot.user}")

@bot.tree.command(name="ping", description="Check bot status")
async def ping(interaction: discord.Interaction):
    await interaction.response.send_message(
        f"Pong! {round(bot.latency * 1000)}ms"
    )

@bot.tree.command(name="help", description="Show bot commands")
async def help_command(interaction: discord.Interaction):
    await interaction.response.send_message(
        "**GRAND CITY CHECKER**\n"
        "/ping - Bot status\n"
        "/verify - Verification\n"
        "/register - Register player\n"
        "/gameinfo - Game information\n"
        "/crmp - CRMP information\n"
        "/serverinfo - Server details"
    )

@bot.tree.command(name="verify", description="Verify yourself")
async def verify(interaction: discord.Interaction):
    await interaction.response.send_message(
        f"Welcome {interaction.user.mention}! Verification received.",
        ephemeral=True
    )

@bot.tree.command(name="register", description="Register your player name")
@app_commands.describe(player_name="Your game player name")
async def register(
    interaction: discord.Interaction,
    player_name: str
):
    await interaction.response.send_message(
        f"Player {player_name} registered for {interaction.user.mention}!",
        ephemeral=True
    )

@bot.tree.command(name="gameinfo", description="Game information")
async def gameinfo(interaction: discord.Interaction):
    await interaction.response.send_message(
        "**GRAND CITY CHECKER**\nGame information coming soon!"
    )

@bot.tree.command(name="crmp", description="CRMP information")
async def crmp(interaction: discord.Interaction):
    await interaction.response.send_message(
        "CRMP integration is being configured."
    )

@bot.tree.command(name="serverinfo", description="Server information")
async def serverinfo(interaction: discord.Interaction):
    guild = interaction.guild
    await interaction.response.send_message(
        f"Server: {guild.name}\nMembers: {guild.member_count}"
    )

@bot.tree.command(name="announce", description="Admin announcement")
@app_commands.checks.has_permissions(manage_guild=True)
async def announce(
    interaction: discord.Interaction,
    message: str
):
    await interaction.response.send_message(
        f"📢 **Announcement**\n{message}"
    )

@bot.tree.command(name="clear", description="Clear messages")
@app_commands.checks.has_permissions(manage_messages=True)
async def clear(
    interaction: discord.Interaction,
    amount: app_commands.Range[int, 1, 50]
):
    await interaction.response.defer(ephemeral=True)
    deleted = await interaction.channel.purge(limit=amount)
    await interaction.followup.send(
        f"Deleted {len(deleted)} messages.",
        ephemeral=True
    )

@bot.event
async def on_member_join(member):
    print(f"New member joined: {member}")

if not TOKEN:
    raise RuntimeError("DISCORD_TOKEN is missing!")

bot.run(TOKEN)

