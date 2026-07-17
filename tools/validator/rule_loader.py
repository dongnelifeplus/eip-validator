import importlib
import inspect
import pkgutil

from tools.validator.rules.base_rule import BaseRule
import tools.validator.rules as rules_pkg


def load_builtin_rules(registry):

    for _, module_name, _ in pkgutil.iter_modules(rules_pkg.__path__):

        if module_name.startswith("__"):
            continue

        if module_name == "base_rule":
            continue

        module = importlib.import_module(
            f"tools.validator.rules.{module_name}"
        )

        for _, cls in inspect.getmembers(module, inspect.isclass):

            if cls is BaseRule:
                continue

            if issubclass(cls, BaseRule):
                registry.register(cls())
