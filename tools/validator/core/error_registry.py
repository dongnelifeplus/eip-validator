import yaml
from pathlib import Path

class ErrorCodeRegistry:
    def __init__(self, yaml_path=None):
        if yaml_path is None:
            yaml_path = Path(__file__).parent.parent / "error_codes.yaml"

        with open(yaml_path, "r", encoding="utf-8") as f:
            self.codes = yaml.safe_load(f)

    def get(self, code):
        return self.codes.get(code)
