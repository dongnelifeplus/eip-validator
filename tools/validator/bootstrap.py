from .core.registry import RuleRegistry
from .core.engine import ValidatorEngine

from .rules.always_pass import AlwaysPassRule
from .rules.required_fields import RequiredFieldsRule


def bootstrap():
    registry = RuleRegistry()

    registry.register(AlwaysPassRule())
    registry.register(RequiredFieldsRule())

    return ValidatorEngine(registry)


if __name__ == "__main__":
    print(bootstrap())
