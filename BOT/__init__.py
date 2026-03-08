# Global bot instance - imported by all plugins
# This file makes 'omuteche' available globally

# This will be set by main.py when the bot is initialized
_bot_instance = None

def set_bot(bot):
    """Call this from main.py to set the global bot instance"""
    global _bot_instance
    _bot_instance = bot
    
    # Also set it in the global scope of this module
    import sys
    import __main__
    sys.modules[__name__].omuteche = bot
    __main__.omuteche = bot
    
    # Try to set in builtins for maximum accessibility
    try:
        import builtins
        builtins.omuteche = bot
    except:
        pass

# For backwards compatibility
@property
def omuteche():
    if _bot_instance is None:
        raise RuntimeError("Bot not initialized. Call set_bot() from main.py first.")
    return _bot_instance

