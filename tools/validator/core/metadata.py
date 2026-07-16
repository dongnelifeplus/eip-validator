from dataclasses import dataclass

@dataclass
class RuleMetadata:
    name: str
    version: str
    description: str = ""
