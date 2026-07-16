from abc import ABC, abstractmethod

class BaseRule(ABC):
    @abstractmethod
    def validate(self, context):
        """Return validation result."""
        raise NotImplementedError
