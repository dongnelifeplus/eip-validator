from dataclasses import dataclass
from typing import Any

@dataclass
class ValidationContext:
    data: dict[str, Any]
    source: str
    object_kind: str
