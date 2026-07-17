from tools.validator.core.yaml_loader import YamlLoader

def test_yaml_loader():

    data = YamlLoader.load("examples/sample.yaml")

    assert data["id"] == "demo-001"
    assert data["kind"] == "Example"
    assert data["version"] == "1.0.0"
    assert data["status"] == "Active"
