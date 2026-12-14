# === Stage 61: Пошаговый ввод ===
# Project: LabNotebook
import datetime


def prompt_experiment_title():
    while True:
        title = input("Experiment title: ").strip()
        if title:
            return title
        print("Title cannot be empty. Please try again.")


def prompt_sample():
    while True:
        sample = input("Sample identifier: ").strip()
        if sample:
            return sample
        print("Sample identifier cannot be empty. Please try again.")


def prompt_date():
    while True:
        raw = input("Date (YYYY-MM-DD): ").strip()
        try:
            return datetime.date.fromisoformat(raw)
        except ValueError:
            print("Invalid date format. Use YYYY-MM-DD and try again.")


def prompt_responsible_person():
    while True:
        person = input("Responsible person: ").strip()
        if person:
            return person
        print("Responsible person cannot be empty. Please try again.")


def collect_experiment():
    print("New experiment entry")
    title = prompt_experiment_title()
    sample = prompt_sample()
    date = prompt_date()
    responsible = prompt_responsible_person()
    return {
        "title": title,
        "sample": sample,
        "date": date,
        "responsible": responsible,
    }
