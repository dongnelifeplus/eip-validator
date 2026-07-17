from tools.validator.core.result import ValidationResult
from tools.validator.core.severity import Severity


def test_result_to_dict():

    r = ValidationResult(
        rule="Demo",
        status="PASS",
        severity=Severity.INFO,
    )

    d = r.to_dict()

    assert d["rule"] == "Demo"
    assert d["status"] == "PASS"
    assert d["severity"] == "INFO"
