# Shared bot client - import this in all plugin files
# This creates a global 'omuteche' variable for Pyrogram handlers

# This module should be imported first in any plugin file
# Usage: from BOT.client import omuteche

# The actual client is created in main.py and assigned here at runtime
__all__ = ['omuteche', 'app', 'bot']

# Placeholder - will be set by main.py
omuteche = None
app = None
bot = None

def set_bot_client(client):
    """Call this from main.py after creating the bot client"""
    global omuteche, app, bot
    omuteche = client
    app = client
    bot = client

