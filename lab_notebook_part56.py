# === Stage 56: Подсказки команд ===
# Project: LabNotebook
import difflib


def suggest_command(name):
    """Return a list of likely-correct command names for a possibly mistyped input.

    Uses difflib to rank candidate commands by similarity to the given name.
    """
    commands = ["add", "list", "show", "edit", "remove", "search", "stats", "help", "quit"]
    matches = difflib.get_close_matches(name, commands, n=3, cutoff=0.6)
    return matches
