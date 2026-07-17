from .base_rule import BaseRule

class StatusRule(BaseRule):

    ALLOWED = {
        "Draft",
        "Review",
        "Approved",
        "Active",
        "Deprecated",
        "Archived"
    }

    def validate(self, context):

        status = context.data.get("status")

        if status not in self.ALLOWED:
            return {
                "status": "FAIL",
                "rule": "StatusRule",
                "code": "CORE-003",
                "message": f"Invalid status: {status}"
            }

        return {
            "status": "PASS",
            "rule": "StatusRule"
        }
