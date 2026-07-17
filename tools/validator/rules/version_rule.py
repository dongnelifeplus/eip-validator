import re

from .base_rule import BaseRule

class VersionRule(BaseRule):

    PATTERN = re.compile(r'^\d+\.\d+\.\d+$')

    def validate(self, context):
        version = context.data.get("version")

        if version is None:
            return {
                "status": "FAIL",
                "rule": "VersionRule",
                "code": "CORE-002",
                "message": "version field is missing"
            }

        if not self.PATTERN.match(str(version)):
            return {
                "status": "FAIL",
                "rule": "VersionRule",
                "code": "CORE-002",
                "message": "invalid semantic version"
            }

        return {
            "status": "PASS",
            "rule": "VersionRule"
        }
