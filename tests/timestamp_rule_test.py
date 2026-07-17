from tools.validator.rules.timestamp_rule import TimestampRule
from tools.validator.core.context import ValidationContext


def test_timestamp_rule_pass():

    context = ValidationContext(
        data={
            "metadata": {
                "createdAt": "2026-07-18T00:00:00Z",
                "updatedAt": "2026-07-18T00:10:00Z"
            }
        },
        source="test",
        object_kind="sample"
    )

    result = TimestampRule().validate(context)

    assert result["status"] == "PASS"


def test_timestamp_rule_fail():

    context = ValidationContext(
        data={
            "metadata": {
                "createdAt": "2026-07-18",
                "updatedAt": "abc"
            }
        },
        source="test",
        object_kind="sample"
    )

    result = TimestampRule().validate(context)

    assert result["status"] == "FAIL"
