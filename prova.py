import discord
from discord import app_commands
import json
import os

TOKEN = os.environ.get("DISCORD_TOKEN")

intents = discord.Intents.default()
bot = discord.Client(intents=intents)
tree = app_commands.CommandTree(bot)

COUNTER_FILE = "counter.json"

def load_counter():
    if os.path.exists(COUNTER_FILE):
        with open(COUNTER_FILE, "r") as f:
            return json.load(f).get("count", 0)
    return 0

def save_counter(value):
    with open(COUNTER_FILE, "w") as f:
        json.dump({"count": value}, f)

counter = load_counter()

@bot.event
async def on_ready():
    await tree.sync()
    print(f"Bot online: {bot.user}")

@tree.command(name="add", description="Aumenta il counter di 1")
async def add(interaction: discord.Interaction):
    global counter
    counter += 1
    save_counter(counter)
    await interaction.response.send_message(f"✅ Counter aumentato! Valore attuale: **{counter}**")

@tree.command(name="remove", description="Diminuisce il counter di 1")
async def remove(interaction: discord.Interaction):
    global counter
    counter -= 1
    save_counter(counter)
    await interaction.response.send_message(f"➖ Counter diminuito! Valore attuale: **{counter}**")

@tree.command(name="count", description="Mostra il valore attuale del counter")
async def count(interaction: discord.Interaction):
    await interaction.response.send_message(f"📊 Valore attuale del counter: **{counter}**")

@tree.command(name="reset", description="Azzera il counter")
async def reset(interaction: discord.Interaction):
    global counter
    counter = 0
    save_counter(counter)
    await interaction.response.send_message("🔄 Counter azzerato!")

bot.run(TOKEN)