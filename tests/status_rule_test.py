from tools.validator.rules.status_rule import StatusRule
from tools.validator.core.context import ValidationContext

def test_status_rule_pass():

    rule = StatusRule()

    context = ValidationContext(
        data={"status": "Active"},
        source="test",
        object_kind="sample"
    )

    result = rule.validate(context)

    assert result["status"] == "PASS"


def test_status_rule_fail():

    rule = StatusRule()

    context = ValidationContext(
        data={"status": "INVALID"},
        source="test",
        object_kind="sample"
    )

    result = rule.validate(context)

    assert result["status"] == "FAIL"
    assert result["code"] == "CORE-003"
