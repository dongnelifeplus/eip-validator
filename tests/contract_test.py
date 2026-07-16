from tools.validator.core.contract import ValidationIssue, ValidationResult

def test_validation_result_pass():
    result = ValidationResult(status="PASS")

    assert result.passed is True
    assert len(result.issues) == 0

def test_validation_result_fail():
    issue = ValidationIssue(
        code="CORE-001",
        message="Missing id"
    )

    result = ValidationResult(
        status="FAIL",
        issues=[issue]
    )

    assert result.passed is False
    assert result.issues[0].code == "CORE-001"
    assert result.issues[0].severity == "ERROR"
