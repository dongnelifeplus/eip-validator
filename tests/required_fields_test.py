from tools.validator.rules.required_fields import RequiredFieldsRule
from tools.validator.core.context import ValidationContext

def test_required_fields_pass():
    rule = RequiredFieldsRule()

    context = ValidationContext(
        data={
            "id": "obj-1",
            "kind": "example",
            "version": "1.0.0",
            "status": "ACTIVE"
        },
        source="test",
        object_kind="example"
    )

    result = rule.validate(context)

    assert result["status"] == "PASS"


def test_required_fields_fail():
    rule = RequiredFieldsRule()

    context = ValidationContext(
        data={
            "id": "obj-1"
        },
        source="test",
        object_kind="example"
    )

    result = rule.validate(context)

    assert result["status"] == "FAIL"
    assert "kind" in result["missing"]
    assert "version" in result["missing"]
    assert "status" in result["missing"]
