from tools.validator.core.severity import Severity


def test_severity_values():
    assert Severity.INFO.value == "INFO"
    assert Severity.WARNING.value == "WARNING"
    assert Severity.ERROR.value == "ERROR"
    assert Severity.FATAL.value == "FATAL"
