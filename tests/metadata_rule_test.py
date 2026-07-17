from tools.validator.rules.metadata_rule import MetadataRule
from tools.validator.core.context import ValidationContext

def test_metadata_rule_fail():

    rule = MetadataRule()

    context = ValidationContext(
        data={},
        source="test",
        object_kind="sample"
    )

    result = rule.validate(context)

    assert result["status"] == "FAIL"

def test_metadata_rule_pass():

    rule = MetadataRule()

    context = ValidationContext(
        data={
            "metadata": {
                "createdAt": "2026-07-17",
                "updatedAt": "2026-07-17"
            }
        },
        source="test",
        object_kind="sample"
    )

    result = rule.validate(context)

    assert result["status"] == "PASS"
