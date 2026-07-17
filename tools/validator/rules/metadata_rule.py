from .base_rule import BaseRule

class MetadataRule(BaseRule):

    def validate(self, context):

        metadata = context.data.get("metadata")

        if metadata is None:
            return {
                "status": "FAIL",
                "rule": "MetadataRule",
                "code": "CORE-005",
                "message": "metadata section is required."
            }

        required = [
            "createdAt",
            "updatedAt"
        ]

        missing = [
            key
            for key in required
            if key not in metadata
        ]

        if missing:
            return {
                "status": "FAIL",
                "rule": "MetadataRule",
                "code": "CORE-006",
                "missing": missing
            }

        return {
            "status": "PASS",
            "rule": "MetadataRule"
        }
