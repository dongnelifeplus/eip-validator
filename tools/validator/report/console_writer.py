class ConsoleWriter:

    def write(self, result):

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
                print("[PASS]", r["rule"])
                passed += 1
            else:
                print("[FAIL]", r["rule"])
                failed += 1

        print()
        print("-" * 40)
        print("Passed :", passed)
        print("Failed :", failed)
        print("-" * 40)
