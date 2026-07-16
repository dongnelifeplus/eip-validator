from .registry import RuleRegistry
from .context import ValidationContext

class ValidatorEngine:
    def __init__(self, registry: RuleRegistry):
        self.registry = registry

    def validate(self, context: ValidationContext):
        results = []

        for rule in self.registry.get_rules():
            results.append(rule.validate(context))

        return {
            "status": "SUCCESS",
            "engine": "READY",
            "rules": self.registry.count(),
            "results": results
        }
