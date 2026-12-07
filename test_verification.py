
from verification_engine import VerificationEngine

from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix
)


# STEP 1: Sample source document
document = [
    "Python was first released in 1991.",
    "Python was created by Guido van Rossum.",
    "Java was developed by James Gosling.",
    "Machine learning is a branch of artificial intelligence.",
    "FAISS is a library for efficient similarity search.",
    "The Earth revolves around the Sun.",
    "Water freezes at 0 degrees Celsius under standard atmospheric pressure.",
    "The capital of France is Paris.",
    "The Moon orbits the Earth."
]


# STEP 2: Evaluation dataset
test_cases = [

    # SUPPORTED claims
    {
        "claim": "Python was first released in 1991.",
        "expected": "SUPPORTED"
    },
    {
        "claim": "James Gosling developed Java.",
        "expected": "SUPPORTED"
    },
    {
        "claim": "Machine learning is a branch of artificial intelligence.",
        "expected": "SUPPORTED"
    },
    {
        "claim": "The Earth revolves around the Sun.",
        "expected": "SUPPORTED"
    },

    # CONTRADICTED claims
    {
        "claim": "Python was first released in 2000.",
        "expected": "CONTRADICTED"
    },
    {
        "claim": "Java was developed by Guido van Rossum.",
        "expected": "CONTRADICTED"
    },
    {
        "claim": "The Earth revolves around the Moon.",
        "expected": "CONTRADICTED"
    },
    {
        "claim": "Water freezes at 100 degrees Celsius under standard atmospheric pressure.",
        "expected": "CONTRADICTED"
    },

    # NOT ENOUGH EVIDENCE claims
    {
        "claim": "Python was invented on Mars.",
        "expected": "NOT ENOUGH EVIDENCE"
    },
    {
        "claim": "FAISS was created by NASA.",
        "expected": "NOT ENOUGH EVIDENCE"
    },
    {
        "claim": "The Eiffel Tower is located in Tokyo.",
        "expected": "NOT ENOUGH EVIDENCE"
    },
    {
        "claim": "The human heart has five chambers.",
        "expected": "NOT ENOUGH EVIDENCE"
    }
]


# STEP 3: Initialize verification engine
engine = VerificationEngine()

actual_labels = []
predicted_labels = []


# STEP 4: Run evaluation
print("\n========== EVALUATION RESULTS ==========")

for i, test in enumerate(test_cases, start=1):

    claim = test["claim"]
    expected = test["expected"]

    result = engine.verify_claim(document, claim)

    predicted = result["verdict"]

    actual_labels.append(expected)
    predicted_labels.append(predicted)

    print("\nTest Case:", i)
    print("Claim:", claim)
    print("Expected:", expected)
    print("Predicted:", predicted)

    if predicted == expected:
        print("Result: PASS")
    else:
        print("Result: FAIL")


# STEP 5: Calculate performance metrics
accuracy = accuracy_score(
    actual_labels,
    predicted_labels
)

print("\n========== PERFORMANCE METRICS ==========")

print("Accuracy:", round(accuracy * 100, 2), "%")

print("\nClassification Report:")

print(
    classification_report(
        actual_labels,
        predicted_labels,
        labels=[
            "SUPPORTED",
            "CONTRADICTED",
            "NOT ENOUGH EVIDENCE"
        ],
        zero_division=0
    )
)


# STEP 6: Confusion Matrix
print("\nConfusion Matrix:")

print(
    confusion_matrix(
        actual_labels,
        predicted_labels,
        labels=[
            "SUPPORTED",
            "CONTRADICTED",
            "NOT ENOUGH EVIDENCE"
        ]
    )
)
