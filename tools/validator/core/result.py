from dataclasses import dataclass, field
from typing import Any

from .severity import Severity


@dataclass(slots=True)
class ValidationResult:

    rule: str

    status: str

    severity: Severity = Severity.ERROR

    code: str | None = None

    message: str = ""

    details: dict[str, Any] = field(default_factory=dict)

    def to_dict(self):

        return {
            "rule": self.rule,
            "status": self.status,
            "severity": self.severity.value,
            "code": self.code,
            "message": self.message,
            "details": self.details,
        }
