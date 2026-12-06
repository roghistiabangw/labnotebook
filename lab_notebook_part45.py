# === Stage 45: Цветной вывод ===
# Project: LabNotebook
import os
import sys

ANSI_RESET = "\033[0m"
ANSI_COLORS = {
    "red": "\033[31m",
    "green": "\033[32m",
    "yellow": "\033[33m",
    "blue": "\033[34m",
    "magenta": "\033[35m",
    "cyan": "\033[36m",
    "white": "\033[37m",
    "bold": "\033[1m",
    "dim": "\033[2m",
}

COLOR_ENABLED = os.environ.get("NO_COLOR") is None and sys.stdout.isatty()


def colorize(text, color):
    if not COLOR_ENABLED:
        return text
    return f"{ANSI_COLORS.get(color, '')}{text}{ANSI_RESET}"


def print_header(title):
    line = colorize("=" * len(title), "cyan")
    print(line)
    print(colorize(title, "bold"))
    print(line)


def print_experiment(exp):
    print(colorize(f"Experiment: {exp.name}", "bold"))
    print(colorize(f"  Sample: {exp.sample}", "green"))
    print(colorize(f"  Date: {exp.date}", "yellow"))
    print(colorize(f"  Owner: {exp.owner}", "magenta"))


def print_measurement(meas):
    label = colorize(meas.label, "white")
    print(f"{label:<20} {meas.value}")
    if meas.unit:
        print(f"{colorize('unit', 'dim'):<20} {meas.unit}")
