from abc import ABC, abstractmethod

from tools.validator.core.context import ValidationContext
from tools.validator.core.result import ValidationResult


class BaseRule(ABC):

    @abstractmethod
    def validate(
        self,
        context: ValidationContext,
    ) -> ValidationResult | dict:
        raise NotImplementedError
