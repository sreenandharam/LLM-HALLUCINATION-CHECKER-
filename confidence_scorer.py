
class ConfidenceScorer:

    def __init__(self):
        self.similarity_weight = 0.3
        self.nli_weight = 0.7

    def calculate_confidence(
        self,
        similarity,
        nli_confidence,
        verdict
    ):

        similarity = float(similarity)
        nli_confidence = float(nli_confidence)

        # Keep similarity between 0 and 1
        similarity = max(0.0, min(1.0, similarity))

        # Validate NLI confidence
        if not 0 <= nli_confidence <= 1:
            raise ValueError(
                "NLI confidence must be between 0 and 1"
            )

        # Calculate combined confidence
        combined_score = (
            self.similarity_weight * similarity
            + self.nli_weight * nli_confidence
        )

        return {
            "verdict": verdict,
            "similarity": round(similarity, 4),
            "nli_confidence": round(nli_confidence, 4),
            "combined_confidence": round(
                combined_score * 100, 2
            )
        }


if __name__ == "__main__":

    scorer = ConfidenceScorer()

    result = scorer.calculate_confidence(
        similarity=0.95,
        nli_confidence=0.98,
        verdict="SUPPORTED"
    )

    print("\nCONFIDENCE SCORING RESULT")
    print("------------------------")

    for key, value in result.items():
        print(f"{key}: {value}")
