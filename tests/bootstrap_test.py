from tools.validator.bootstrap import bootstrap
from tools.validator.core.engine import ValidatorEngine

def test_bootstrap():
    engine = bootstrap()
    assert isinstance(engine, ValidatorEngine)
