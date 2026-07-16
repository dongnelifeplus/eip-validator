from .core.registry import RuleRegistry
from .core.engine import ValidatorEngine
from .rules.always_pass import AlwaysPassRule

def bootstrap():
    registry = RuleRegistry()
    registry.register(AlwaysPassRule())
    return ValidatorEngine(registry)

if __name__ == "__main__":
    print(bootstrap())
