from datetime import datetime

from .base_rule import BaseRule


class TimestampRule(BaseRule):

    def validate(self, context):

        metadata = context.data.get("metadata", {})

        created = metadata.get("createdAt")
        updated = metadata.get("updatedAt")

        if created is None or updated is None:
            return {
                "status": "PASS",
                "rule": "TimestampRule"
            }

        try:
            created_dt = datetime.fromisoformat(
                created.replace("Z", "+00:00")
            )

            updated_dt = datetime.fromisoformat(
                updated.replace("Z", "+00:00")
            )

        except ValueError:

            return {
                "status": "FAIL",
                "rule": "TimestampRule",
                "code": "CORE-007",
                "message": "Invalid ISO-8601 timestamp."
            }

        if updated_dt < created_dt:

            return {
                "status": "FAIL",
                "rule": "TimestampRule",
                "code": "CORE-008",
                "message": "updatedAt must not be earlier than createdAt."
            }

        return {
            "status": "PASS",
            "rule": "TimestampRule"
        }
