# === Stage 76: Обработка ошибок верхнего уровня ===
# Project: LabNotebook
def run_experiment_safe(func, *args):
    """Execute an experiment function, translating failures into clear messages."""
    try:
        return func(*args)
    except ValueError as exc:
        return ("value_error", f"Invalid input: {exc}")
    except KeyError as exc:
        return ("key_error", f"Missing record: {exc}")
    except FileNotFoundError as exc:
        return ("not_found", f"Experiment file unavailable: {exc}")
    except TypeError as exc:
        return ("type_error", f"Bad argument types: {exc}")
    except Exception as exc:
        return ("generic_error", f"Unexpected failure: {exc}")


def finalize_experiment(func, *args):
    """Run an experiment and return a structured result with a status code."""
    status, message = run_experiment_safe(func, *args)
    return {"status": status, "message": message}


def main():
    def add_sample(sample_id, label):
        if not sample_id:
            raise ValueError("sample_id must not be empty")
        return f"Recorded sample {sample_id}: {label}"

    result = finalize_experiment(add_sample, "S-101", "Water")
    print(result)

    result = finalize_experiment(add_sample, "", "Water")
    print(result)


if __name__ == "__main__":
    main()
