# === Stage 57: Справка по командам ===
# Project: LabNotebook
HELP_COMMANDS = {
    "add": "Add a new experiment. "
           "Example: add 'Boiling Water' sample='Water' date='2025-01-01' owner='Alice'",
    "list": "List all experiments. "
            "Example: list",
    "show": "Show details of one experiment. "
             "Example: show exp_001",
    "measure": "Record a measurement for an experiment. "
                "Example: measure exp_001 value=100.5 unit='C' note='hot'",
    "samples": "List all samples. "
               "Example: samples",
    "summary": "Show a short summary of all experiments. "
               "Example: summary",
    "help": "Show this help screen. "
            "Example: help",
    "quit": "Exit the program. "
            "Example: quit",
}

HELP_HEADER = "LabNotebook commands:"
HELP_FOOTER = "Type 'help' anytime for this list."


def print_help():
    print(HELP_HEADER)
    for command in sorted(HELP_COMMANDS):
        print(f"  {command:<10} {HELP_COMMANDS[command]}")
    print(HELP_FOOTER)


def show_usage(command):
    if command in HELP_COMMANDS:
        print(f"Usage: {command}")
        print(HELP_COMMANDS[command])
    else:
        print(f"Unknown command: {command}")
        print("Type 'help' to see all commands.")
