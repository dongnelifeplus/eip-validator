from .base_rule import BaseRule

class AlwaysPassRule(BaseRule):
    def validate(self, context):
        return {
            "status": "PASS",
            "rule": "AlwaysPassRule",
            "message": "Validation succeeded."
        }
