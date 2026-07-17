import sys

from .bootstrap import bootstrap

def main():

    if len(sys.argv) != 3:
        print("Usage:")
        print("python -m tools.validator validate <yaml>")
        sys.exit(1)

    command = sys.argv[1]

    if command != "validate":
        print("Unknown command.")
        sys.exit(1)

    engine = bootstrap()
    result = engine.validate_file(sys.argv[2])

    print("=" * 40)
    print("EIP VALIDATOR")
    print("=" * 40)
    print()

    print("Engine :", result["engine"])
    print("Rules  :", result["rules"])
    print()

    passed = 0
    failed = 0

    for r in result["results"]:
        if r["status"] == "PASS":
            passed += 1
            print(f"[PASS] {r['rule']}")
        else:
            failed += 1
            print(f"[FAIL] {r['rule']}")

            if "code" in r:
                print(f"       Code    : {r['code']}")
            if "message" in r:
                print(f"       Message : {r['message']}")
            if "missing" in r:
                print(f"       Missing : {', '.join(r['missing'])}")

    print()
    print("-" * 40)
    print(f"Passed : {passed}")
    print(f"Failed : {failed}")
    print("-" * 40)

    if failed:
        print("Validation FAILED")
        sys.exit(1)

    print("Validation SUCCESS")
    sys.exit(0)

if __name__ == "__main__":
    main()
