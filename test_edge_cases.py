
from verification_engine import VerificationEngine


engine = VerificationEngine()


test_cases = [

    {
        "name": "Direct supporting evidence",
        "document": [
            "The Pacific Ocean is the largest ocean on Earth."
        ],
        "claim": "The Pacific Ocean is the largest ocean on Earth.",
        "expected": "SUPPORTED"
    },

    {
        "name": "Direct contradicting evidence",
        "document": [
            "The capital of Italy is Rome."
        ],
        "claim": "The capital of Italy is Milan.",
        "expected": "CONTRADICTED"
    },

    {
        "name": "Unrelated evidence",
        "document": [
            "The Pacific Ocean is the largest ocean on Earth."
        ],
        "claim": "The Eiffel Tower is located in Paris.",
        "expected": "NOT ENOUGH EVIDENCE"
    },

    {
        "name": "Paraphrased supporting evidence",
        "document": [
            "Earth takes approximately 365 days to complete one orbit around the Sun."
        ],
        "claim": "Earth takes about 365 days to orbit the Sun.",
        "expected": "SUPPORTED"
    }

]


print("\n========== EDGE CASE TESTING ==========")

passed = 0
failed = 0

for i, test in enumerate(test_cases, start=1):

    print("\n--------------------------------")
    print("TEST:", i)
    print("Test name:", test["name"])
    print("Claim:", test["claim"])

    result = engine.verify_claim(
        test["document"],
        test["claim"]
    )

    actual = result["verdict"]
    expected = test["expected"]

    print("Expected:", expected)
    print("Actual:", actual)
    print("Evidence:", result.get("evidence"))
    print("Confidence:", result.get("combined_confidence", 0))
    print("Explanation:", result["explanation"])

    if actual == expected:
        print("TEST RESULT: PASS")
        passed += 1
    else:
        print("TEST RESULT: FAIL")
        failed += 1


print("\n========== FINAL TEST SUMMARY ==========")
print("Total tests:", len(test_cases))
print("Passed:", passed)
print("Failed:", failed)

accuracy = (passed / len(test_cases)) * 100

print("Accuracy:", round(accuracy, 2), "%")
print("\n========== TESTING COMPLETED ==========")
