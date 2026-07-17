from tools.validator.core.error_registry import ErrorCodeRegistry

def test_error_registry_load():
    registry = ErrorCodeRegistry()

    item = registry.get("CORE-001")

    assert item is not None
    assert item["severity"] == "ERROR"
    assert item["title"] == "Missing Required Field"
