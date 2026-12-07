
from retrieval.evidence_retriever import EvidenceRetriever
from NLI.nli_checker import NLIChecker
from SCORING.confidence_scorer import ConfidenceScorer


class VerificationEngine:

    def __init__(self):

        print("Initializing Verification Engine...")

        self.retriever = EvidenceRetriever()
        self.nli_checker = NLIChecker()
        self.scorer = ConfidenceScorer()

        # Minimum similarity required to consider evidence relevant
        self.similarity_threshold = 0.70

        print("Verification Engine Ready!")

    # Generate explanation based on the final verdict
    def get_explanation(self, verdict):

        if verdict == "SUPPORTED":
            return "The retrieved evidence supports the claim."

        elif verdict == "CONTRADICTED":
            return "The retrieved evidence conflicts with the claim."

        else:
            return (
                "No sufficiently relevant evidence was found "
                "to verify the claim."
            )

    def verify_claim(self, document_sentences, claim):

        # STEP 1: Retrieve relevant evidence
        print("\nRetrieving evidence...")

        self.retriever.build_index(document_sentences)

        retrieved_results = self.retriever.retrieve(
            claim,
            top_k=3
        )

        # Handle cases where no evidence is retrieved
        if not retrieved_results:
            verdict = "NOT ENOUGH EVIDENCE"

            return {
                "claim": claim,
                "verdict": verdict,
                "evidence": None,
                "similarity": 0,
                "nli_confidence": 0,
                "combined_confidence": 0,
                "explanation": self.get_explanation(verdict)
            }

        # STEP 2: Check retrieved evidence using NLI
        print("Checking evidence using NLI...")

        verified_results = []

        for item in retrieved_results:

            evidence = item["evidence"]
            similarity = item["similarity"]

            nli_result = self.nli_checker.check_claim(
                evidence,
                claim
            )

            print("\nDEBUG INFORMATION")
            print("Evidence:", evidence)
            print("Similarity:", similarity)
            print("NLI Verdict:", nli_result["verdict"])
            print("NLI Confidence:", nli_result["confidence"])

            # STEP 3: Ignore evidence below relevance threshold
            if similarity < self.similarity_threshold:

                print(
                    "Status: Evidence is not sufficiently relevant."
                )

                continue

            # STEP 4: Calculate confidence for relevant evidence
            score_result = self.scorer.calculate_confidence(
                similarity,
                nli_result["confidence"],
                nli_result["verdict"]
            )

            verified_results.append({
                "evidence": evidence,
                "nli_verdict": nli_result["verdict"],
                "nli_confidence": nli_result["confidence"],
                "similarity": similarity,
                "confidence": score_result["combined_confidence"]
            })

        # STEP 5: Handle cases where no relevant evidence exists
        if not verified_results:

            verdict = "NOT ENOUGH EVIDENCE"

            return {
                "claim": claim,
                "verdict": verdict,
                "evidence": None,
                "similarity": 0,
                "nli_confidence": 0,
                "combined_confidence": 0,
                "explanation": self.get_explanation(verdict)
            }

        # STEP 6: Select the strongest relevant evidence
        best_result = max(
            verified_results,
            key=lambda x: x["confidence"]
        )

        # STEP 7: Generate final explanation
        final_verdict = best_result["nli_verdict"]

        explanation = self.get_explanation(final_verdict)

        # STEP 8: Return final verification result
        return {
            "claim": claim,
            "verdict": final_verdict,
            "evidence": best_result["evidence"],
            "similarity": round(best_result["similarity"], 4),
            "nli_confidence": best_result["nli_confidence"],
            "combined_confidence": best_result["confidence"],
            "explanation": explanation
        }


if __name__ == "__main__":

    document = [
        "Python was created by Guido van Rossum.",
        "Python was first released in 1991.",
        "Java was developed by James Gosling.",
        "Machine learning is a branch of artificial intelligence.",
        "FAISS is used for efficient similarity search."
    ]

    claim = "Python was first released in 1991."

    engine = VerificationEngine()

    result = engine.verify_claim(document, claim)

    print("\nFINAL VERIFICATION RESULT")
    print("-------------------------")

    for key, value in result.items():
        print(f"{key}: {value}")
