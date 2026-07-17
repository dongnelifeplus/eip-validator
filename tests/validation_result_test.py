from tools.validator.core.result import ValidationResult
from tools.validator.core.severity import Severity


def test_validation_result():

    result = ValidationResult(
        rule="DemoRule",
        status="PASS",
        severity=Severity.INFO,
    )

    d = result.to_dict()

    assert d["rule"] == "DemoRule"
    assert d["status"] == "PASS"
    assert d["severity"] == "INFO"
