
from transformers import pipeline


class NLIChecker:

    def __init__(self):

        print("Loading NLI model...")

        self.model_name = "cross-encoder/nli-deberta-v3-small"

        self.classifier = pipeline(
            "text-classification",
            model=self.model_name,
            tokenizer=self.model_name
        )

        print("NLI model loaded successfully!")


    def check_claim(self, evidence, claim):

        results = self.classifier(
            {
                "text": evidence,
                "text_pair": claim
            },
            top_k=None
        )

        scores = results[0] if isinstance(results[0], list) else results

        best_result = max(scores, key=lambda x: x["score"])

        label = best_result["label"].lower()

        if "entailment" in label:
            verdict = "SUPPORTED"

        elif "contradiction" in label:
            verdict = "CONTRADICTED"

        else:
            verdict = "NOT ENOUGH EVIDENCE"

        return {
            "claim": claim,
            "evidence": evidence,
            "verdict": verdict,
            "confidence": round(best_result["score"], 4)
        }


if __name__ == "__main__":

    checker = NLIChecker()

    evidence = "Python was first released in 1991."

    claim = "Python was released in 1991."

    result = checker.check_claim(evidence, claim)

    print("\nNLI VERIFICATION RESULT")
    print("-----------------------")

    for key, value in result.items():
        print(f"{key}: {value}")
