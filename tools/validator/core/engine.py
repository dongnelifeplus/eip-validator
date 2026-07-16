from .registry import RuleRegistry
from .context import ValidationContext

class ValidatorEngine:
    def __init__(self, registry: RuleRegistry):
        self.registry = registry

    def validate(self, context: ValidationContext):
        return {
            "status": "SUCCESS",
            "engine": "READY",
            "rules": len(self.registry.get_rules())
        }
