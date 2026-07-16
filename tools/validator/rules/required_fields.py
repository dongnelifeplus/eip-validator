from .base_rule import BaseRule

class RequiredFieldsRule(BaseRule):
    REQUIRED_FIELDS = [
        "id",
        "kind",
        "version",
        "status"
    ]

    def validate(self, context):
        missing = [
            field
            for field in self.REQUIRED_FIELDS
            if field not in context.data
        ]

        if missing:
            return {
                "status": "FAIL",
                "rule": "RequiredFieldsRule",
                "missing": missing
            }

        return {
            "status": "PASS",
            "rule": "RequiredFieldsRule"
        }
