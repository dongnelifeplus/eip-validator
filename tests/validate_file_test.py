from tools.validator.bootstrap import bootstrap

def test_validate_file():

    engine = bootstrap()

    result = engine.validate_file(
        "examples/sample.yaml"
    )

    assert result["status"] == "SUCCESS"

    assert result["rules"] == len(result["results"])

    assert all(
        r["status"] == "PASS"
        for r in result["results"]
    )
