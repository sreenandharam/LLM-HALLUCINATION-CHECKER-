
from verification_engine import VerificationEngine

from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix
)


# Each test has its own evidence document.
test_cases = [

    # SUPPORTED
    {
        "claim": "The Sun is a star.",
        "document": ["The Sun is a star."],
        "expected": "SUPPORTED"
    },
    {
        "claim": "The capital of Japan is Tokyo.",
        "document": ["Tokyo is the capital city of Japan."],
        "expected": "SUPPORTED"
    },
    {
        "claim": "An adult human normally has 206 bones.",
        "document": ["The adult human skeleton normally contains 206 bones."],
        "expected": "SUPPORTED"
    },
    {
        "claim": "The chemical formula of water is H2O.",
        "document": ["Water has the chemical formula H2O."],
        "expected": "SUPPORTED"
    },
    {
        "claim": "The Earth is a planet.",
        "document": ["Earth is one of the planets in our Solar System."],
        "expected": "SUPPORTED"
    },

    # CONTRADICTED
    {
        "claim": "The capital of France is Rome.",
        "document": ["The capital of France is Paris, not Rome."],
        "expected": "CONTRADICTED"
    },
    {
        "claim": "Water freezes at 100 degrees Celsius.",
        "document": ["Water freezes at 0 degrees Celsius under standard atmospheric pressure, not 100 degrees."],
        "expected": "CONTRADICTED"
    },
    {
        "claim": "The Sun revolves around the Earth.",
        "document": ["The Earth revolves around the Sun, not the other way around."],
        "expected": "CONTRADICTED"
    },
    {
        "claim": "The human heart has five chambers.",
        "document": ["The human heart has four chambers, not five."],
        "expected": "CONTRADICTED"
    },
    {
        "claim": "Mercury is the farthest planet from the Sun.",
        "document": ["Mercury is the closest planet to the Sun, not the farthest."],
        "expected": "CONTRADICTED"
    },

    # NOT ENOUGH EVIDENCE
    {
        "claim": "The Eiffel Tower is located in Tokyo.",
        "document": ["Water is made up of hydrogen and oxygen."],
        "expected": "NOT ENOUGH EVIDENCE"
    },
    {
        "claim": "The first computer was invented in 1800.",
        "document": ["The Moon orbits the Earth."],
        "expected": "NOT ENOUGH EVIDENCE"
    },
    {
        "claim": "A blue whale can fly.",
        "document": ["Python is a popular programming language."],
        "expected": "NOT ENOUGH EVIDENCE"
    },
    {
        "claim": "The Amazon rainforest is located in Antarctica.",
        "document": ["Java was developed by James Gosling."],
        "expected": "NOT ENOUGH EVIDENCE"
    },
    {
        "claim": "The human brain contains exactly ten million neurons.",
        "document": ["The Earth revolves around the Sun."],
        "expected": "NOT ENOUGH EVIDENCE"
    }
]


engine = VerificationEngine()

actual = []
predicted = []

print("\n========== GENERALIZATION EVALUATION ==========")

for i, test in enumerate(test_cases, start=1):

    result = engine.verify_claim(
        test["document"],
        test["claim"]
    )

    expected = test["expected"]
    prediction = result["verdict"]

    actual.append(expected)
    predicted.append(prediction)

    status = "PASS" if expected == prediction else "FAIL"

    print(f"\nTest Case: {i}")
    print("Claim:", test["claim"])
    print("Expected:", expected)
    print("Predicted:", prediction)
    print("Result:", status)


print("\n========== PERFORMANCE METRICS ==========")

accuracy = accuracy_score(actual, predicted)

print("Accuracy:", round(accuracy * 100, 2), "%")

labels = [
    "SUPPORTED",
    "CONTRADICTED",
    "NOT ENOUGH EVIDENCE"
]

print("\nClassification Report:")
print(
    classification_report(
        actual,
        predicted,
        labels=labels,
        zero_division=0
    )
)

print("\nConfusion Matrix:")
print(confusion_matrix(actual, predicted, labels=labels))
