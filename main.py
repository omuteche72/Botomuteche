import asyncio
import json
# Set up event loop BEFORE importing pyrogram (fix for Python 3.10+)
loop = asyncio.new_event_loop()
asyncio.set_event_loop(loop)

from pyrogram import Client, filters 
from FUNC.server_stats import *

plugins = dict(root="BOT")

with open("FILES/config.json", "r", encoding="utf-8") as f:
    DATA      = json.load(f)
    API_ID    = DATA["API_ID"]
    API_HASH  = DATA["API_HASH"]
    BOT_TOKEN = DATA["BOT_TOKEN"]

user = Client( 
            "Scrapper", 
             api_id   = API_ID, 
             api_hash = API_HASH
              )

bot = Client(
    "MY_BOT", 
    api_id    = API_ID, 
    api_hash  = API_HASH, 
    bot_token = BOT_TOKEN, 
    plugins   = plugins 
)

# Make bot available as 'omuteche' for all plugin files
import builtins
builtins.omuteche = bot



if __name__ == "__main__":
    # send_server_alert()
    print("Done Bot Active ✅")
    print("NOW START BOT ONCE MY MASTER")

    bot.run()

