# === Stage 53: Подкоманды argparse ===
# Project: LabNotebook
import argparse
import datetime


def _add_experiment(args):
    experiment = Experiment(
        name=args.name,
        sample=args.sample,
        date=args.date,
        responsible=args.responsible,
    )
    store.add_experiment(experiment)
    print(f"Experiment '{experiment.name}' added.")


def _list_experiments(args):
    for experiment in store.experiments:
        print(experiment)


def _show_experiment(args):
    experiment = store.get_experiment(args.name)
    if experiment is None:
        print(f"No experiment found with name '{args.name}'.")
        return
    print(experiment)


def build_parser():
    parser = argparse.ArgumentParser(prog="labnotebook", description="Laboratory notebook CLI.")
    subparsers = parser.add_subparsers(dest="command")

    add_parser = subparsers.add_parser("add", help="Add a new experiment.")
    add_parser.add_argument("name", help="Experiment name.")
    add_parser.add_argument("sample", help="Sample identifier.")
    add_parser.add_argument("date", help="Experiment date (YYYY-MM-DD).")
    add_parser.add_argument("responsible", help="Person responsible.")
    add_parser.set_defaults(func=_add_experiment)

    list_parser = subparsers.add_parser("list", help="List all experiments.")
    list_parser.set_defaults(func=_list_experiments)

    show_parser = subparsers.add_parser("show", help="Show experiment details by name.")
    show_parser.add_argument("name", help="Experiment name.")
    show_parser.set_defaults(func=_show_experiment)

    return parser
