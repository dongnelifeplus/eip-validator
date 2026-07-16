from dataclasses import dataclass

@dataclass
class ValidationIssue:
    code: str
    message: str
