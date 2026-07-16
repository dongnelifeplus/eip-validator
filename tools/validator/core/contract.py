from dataclasses import dataclass, field

@dataclass
class ValidationIssue:
    code: str
    message: str
    severity: str = "ERROR"


@dataclass
class ValidationResult:
    status: str
    issues: list[ValidationIssue] = field(default_factory=list)

    @property
    def passed(self):
        return self.status == "PASS"
