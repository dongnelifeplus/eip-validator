from .core.registry import RuleRegistry
from .core.engine import ValidatorEngine

def bootstrap():
    registry = RuleRegistry()
    engine = ValidatorEngine(registry)
    return engine

if __name__ == "__main__":
    print(bootstrap())
