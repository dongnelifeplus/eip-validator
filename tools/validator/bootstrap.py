from .core.registry import RuleRegistry
from .core.engine import ValidatorEngine
from .rule_loader import load_builtin_rules


def bootstrap():

    registry = RuleRegistry()

    load_builtin_rules(registry)

    return ValidatorEngine(registry)


if __name__ == "__main__":
    print(bootstrap())
