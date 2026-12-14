# === Stage 58: Алиасы команд ===
# Project: LabNotebook
import argparse
import datetime

ALIASES = {
    "add": "add_experiment",
    "sample": "add_sample",
    "date": "add_date",
    "owner": "add_owner",
    "measure": "add_measurement",
    "list": "list_experiments",
    "show": "show_experiment",
    "del": "delete_experiment",
    "meas": "list_measurements",
    "sum": "sum_measurements",
    "conclude": "add_conclusion",
    "conc": "add_conclusion",
}


def register_aliases(parser):
    """Attach short command aliases to the given parser."""
    for alias, full in ALIASES.items():
        sub = parser.find_action(full)
        if sub is not None and getattr(sub, "help", None):
            setattr(sub, "_aliases", getattr(sub, "_aliases", []) + [alias])


class CommandRegistry:
    """Maps short aliases and full names to handler functions."""

    def __init__(self):
        self._map = {}

    def register(self, name, handler):
        self._map[name.lower()] = handler

    def add_aliases(self, aliases):
        for alias, full in aliases.items():
            if full in self._map:
                self._map[alias.lower()] = self._map[full]

    def resolve(self, token):
        return self._map.get(token.lower())

    def __contains__(self, token):
        return token.lower() in self._map


def build_parser_with_aliases(commands, aliases):
    parser = argparse.ArgumentParser(prog="labnotebook")
    for name, func in commands.items():
        sub = parser.add_subparsers(dest=name, help=func.__doc__.strip().splitlines()[0] if func.__doc__ else "")
        sub.add_argument("name", nargs="?", default=None)
        sub.add_argument("--owner", "-o", default=None)
        sub.add_argument("--date", "-d", default=None)
        sub.set_defaults(func=func)
    register_aliases(parser)
    return parser


def today_iso():
    return datetime.date.today().isoformat()


def alias_summary(aliases):
    return ", ".join(f"{a}={f}" for a, f in aliases.items())


if __name__ == "__main__":
    reg = CommandRegistry()
    reg.register("add_experiment", lambda args: print("add_experiment", args))
    reg.add_aliases(ALIASES)
    parser = argparse.ArgumentParser(prog="labnotebook")
    parser.add_argument("command", help="command name or alias")
    args = parser.parse_args()
    handler = reg.resolve(args.command)
    if handler is None:
        print(f"unknown command: {args.command}")
    else:
        handler(args)
