# === Stage 54: Подкоманды изменения ===
# Project: LabNotebook
def build_parser(subparsers):
    lab = subparsers.add_parser("lab", help="Manage lab experiments")
    sub = lab.add_subparsers(dest="command", help="Lab subcommand")
    sub.add_parser("add", help="Add a new experiment")
    sub.add_parser("list", help="List all experiments")
    sub.add_parser("show", help="Show a single experiment")
    sub.add_parser("edit", help="Edit an existing experiment")
    sub.add_parser("delete", help="Delete an experiment")
    sub.add_parser("report", help="Generate a report")
    return lab


def parse_edit_args(args):
    return {
        "id": args.id,
        "title": args.title,
        "sample": args.sample,
        "date": args.date,
        "owner": args.owner,
    }


def parse_delete_args(args):
    return {"id": args.id}


def parse_report_args(args):
    return {
        "kind": args.kind,
        "sample": args.sample,
        "owner": args.owner,
        "from": args.from_date,
        "to": args.to_date,
    }
