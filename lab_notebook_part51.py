# === Stage 51: Интерактивное меню ===
# Project: LabNotebook
COMMANDS = {
    "list": show_experiments,
    "add": add_experiment,
    "show": show_experiment,
    "exit": exit_menu,
}

def show_experiments(experiments):
    if not experiments:
        print("No experiments recorded yet.")
        return
    for i, exp in enumerate(experiments, start=1):
        print(f"[{i}] {exp['name']} | {exp['sample']} | {exp['date']} | {exp['responsible']}")

def add_experiment(experiments):
    name = input("Experiment name: ").strip()
    sample = input("Sample: ").strip()
    date = input("Date (YYYY-MM-DD): ").strip()
    responsible = input("Responsible: ").strip()
    experiments.append({
        "name": name,
        "sample": sample,
        "date": date,
        "responsible": responsible,
    })
    print(f"Experiment '{name}' added.")

def show_experiment(experiments, index):
    if index in experiments:
        exp = experiments[index]
        print(f"Name: {exp['name']}")
        print(f"Sample: {exp['sample']}")
        print(f"Date: {exp['date']}")
        print(f"Responsible: {exp['responsible']}")
    else:
        print(f"No experiment at index {index}.")

def exit_menu():
    print("Exiting LabNotebook. Goodbye.")

def experiment_menu(experiments):
    while True:
        command = input("LabNotebook (l/add/show/exit): ").strip().lower()
        handler = COMMANDS.get(command)
        if handler is None:
            print("Unknown command. Try: list, add, show, exit.")
            continue
        if command == "list":
            show_experiments(experiments)
        elif command == "add":
            add_experiment(experiments)
        elif command == "show":
            index = int(input("Experiment index: ").strip())
            show_experiment(experiments, index)
        elif command == "exit":
            exit_menu()
            break
