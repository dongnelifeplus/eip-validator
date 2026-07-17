from tools.validator.bootstrap import bootstrap


def test_builtin_rules_loaded():

    engine = bootstrap()

    assert engine.registry.count() >= 6
