# === Stage 77: Система плагинов ===
# Project: LabNotebook
from typing import Callable, Dict, Any

ExtensionRegistry = Dict[str, Callable[..., Any]]


class ExperimentPlugin:
    def __init__(self, name: str, handler: Callable[..., Any], description: str = ""):
        self.name = name
        self.handler = handler
        self.description = description

    def __call__(self, *args, **kwargs) -> Any:
        return self.handler(*args, **kwargs)


def register_plugin(registry: ExtensionRegistry, plugin: ExperimentPlugin) -> None:
    registry[plugin.name] = plugin


def run_experiment_plugin(
    registry: ExtensionRegistry,
    experiment_id: str,
    measurement_id: str,
    sample_name: str,
) -> Any:
    plugin = registry.get("sample_inspector")
    if plugin is None:
        raise KeyError(f"Plugin 'sample_inspector' is not registered")
    return plugin(sample_name)


def list_registered_plugins(registry: ExtensionRegistry) -> list:
    names = list(registry.keys())
    names.sort()
    return names


def main() -> None:
    registry: ExtensionRegistry = {}

    def inspect_sample(sample_name: str) -> str:
        return f"Sample '{sample_name}' inspected by sample_inspector plugin"

    plugin = ExperimentPlugin("sample_inspector", inspect_sample, "Inspects sample metadata")
    register_plugin(registry, plugin)

    print("Registered plugins:", list_registered_plugins(registry))
    result = run_experiment_plugin(registry, "EXP-001", "MEAS-001", "Sample-A")
    print("Plugin output:", result)


if __name__ == "__main__":
    main()
