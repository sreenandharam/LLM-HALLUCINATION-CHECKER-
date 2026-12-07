
import os
import sys

# Get the folder containing this file
CURRENT_DIR = os.path.dirname(os.path.abspath(__file__))

# Add SCORING folder to Python's import path
sys.path.insert(0, CURRENT_DIR)

from confidence_scorer import ConfidenceScorer


scorer = ConfidenceScorer()

test_cases = [
    {
        "similarity": 0.95,
        "nli_confidence": 0.98,
        "verdict": "SUPPORTED"
    },
    {
        "similarity": 0.85,
        "nli_confidence": 0.99,
        "verdict": "CONTRADICTED"
    },
    {
        "similarity": 0.0,
        "nli_confidence": 0.0,
        "verdict": "NOT ENOUGH EVIDENCE"
    },
    {
        "similarity": 0.50,
        "nli_confidence": 0.80,
        "verdict": "SUPPORTED"
    }
]


print("\n========== CONFIDENCE SCORING TEST ==========")

for i, test in enumerate(test_cases, start=1):

    result = scorer.calculate_confidence(
        similarity=test["similarity"],
        nli_confidence=test["nli_confidence"],
        verdict=test["verdict"]
    )

    print("\n--------------------------------")
    print("TEST:", i)
    print("Verdict:", result["verdict"])
    print("Similarity:", result["similarity"])
    print("NLI Confidence:", result["nli_confidence"])
    print(
        "Combined Confidence:",
        result["combined_confidence"],
        "%"
    )


print("\n========== TESTING COMPLETED ==========")
