
from verification_engine import VerificationEngine


# Evidence document containing different facts
document = [
    "The Sun is a star.",
    "The Earth revolves around the Sun, not the Moon.",
    "The capital of France is Paris, not Rome.",
    "Water freezes at 0 degrees Celsius under standard atmospheric pressure.",
    "Tokyo is the capital of Japan.",
    "The adult human heart has four chambers."
]


# Multiple claims to verify
claims = [
    "The Sun is a star.",
    "The Earth revolves around the Moon.",
    "The capital of France is Rome.",
    "Water freezes at 0 degrees Celsius.",
    "The Eiffel Tower is located in Tokyo."
]


engine = VerificationEngine()

print("\n========== MULTIPLE CLAIM VERIFICATION ==========")

for i, claim in enumerate(claims, start=1):

    result = engine.verify_claim(document, claim)

    print("\n--------------------------------")
    print("CLAIM", i)
    print("Statement:", claim)
    print("Verdict:", result["verdict"])
    print("Explanation:", result["explanation"])
    print("Evidence:", result.get("evidence"))
    print(
        "Confidence:",
        result.get("combined_confidence", 0),
        "%"
    )

print("\n========== VERIFICATION COMPLETED ==========")
