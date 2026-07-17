from tools.validator.bootstrap import bootstrap


def test_auto_rule_discovery():

    engine = bootstrap()

    names = [
        type(rule).__name__
        for rule in engine.registry.get_rules()
    ]

    assert "AlwaysPassRule" in names
    assert "RequiredFieldsRule" in names
    assert "VersionRule" in names
    assert "StatusRule" in names
    assert "MetadataRule" in names
    assert "TimestampRule" in names
