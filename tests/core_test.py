from tools.validator.core.engine import ValidatorEngine
from tools.validator.core.registry import RuleRegistry
from tools.validator.core.context import ValidationContext
from tools.validator.bootstrap import bootstrap

def test_engine_creation():
    registry = RuleRegistry()
    engine = ValidatorEngine(registry)
    assert engine is not None

def test_registry_creation():
    registry = RuleRegistry()
    assert registry is not None

def test_bootstrap():
    engine = bootstrap()
    assert isinstance(engine, ValidatorEngine)

def test_validate():
    registry = RuleRegistry()
    engine = ValidatorEngine(registry)

    context = ValidationContext(
        data={},
        source="test",
        object_kind="sample"
    )

    result = engine.validate(context)

    assert result["status"] == "SUCCESS"

def test_engine_executes_rule():

    engine = bootstrap()

    context = ValidationContext(
        data={},
        source="test",
        object_kind="sample"
    )

    result = engine.validate(context)

    assert result["status"] == "SUCCESS"

    assert result["rules"] == len(result["results"])

    assert result["results"][0]["status"] == "PASS"

    failures = [
        r for r in result["results"]
        if r["status"] == "FAIL"
    ]

    assert len(failures) >= 2
