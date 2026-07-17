from .registry import RuleRegistry
from .context import ValidationContext
from .yaml_loader import YamlLoader
from .result import ValidationResult


class ValidatorEngine:
    def __init__(self, registry: RuleRegistry):
        self.registry = registry

    def validate(self, context: ValidationContext):
        results = []

        for rule in self.registry.get_rules():
            result = rule.validate(context)

            if isinstance(result, ValidationResult):
                results.append(result.to_dict())
            else:
                results.append(result)

        return {
            "status": "SUCCESS",
            "engine": "READY",
            "rules": self.registry.count(),
            "results": results,
        }

    def validate_file(self, path):
        data = YamlLoader.load(path)

        context = ValidationContext(
            data=data,
            source=str(path),
            object_kind=data.get("kind", ""),
        )

        return self.validate(context)
