
from sentence_transformers import SentenceTransformer
import faiss
import numpy as np


class EvidenceRetriever:

    def __init__(self):
        # Load the sentence embedding model
        self.model = SentenceTransformer(
            "sentence-transformers/all-MiniLM-L6-v2"
        )

        self.index = None
        self.sentences = []

    def build_index(self, document_sentences):

        self.sentences = document_sentences

        # Convert sentences into embeddings
        embeddings = self.model.encode(
            self.sentences,
            convert_to_numpy=True
        )

        # Normalize embeddings
        faiss.normalize_L2(embeddings)

        # Create FAISS search index
        dimension = embeddings.shape[1]

        self.index = faiss.IndexFlatIP(dimension)

        self.index.add(embeddings.astype("float32"))

    def retrieve(self, claim, top_k=3):

        if self.index is None:
            raise ValueError("Please build the index first.")

        # Convert claim into embedding
        claim_embedding = self.model.encode(
            [claim],
            convert_to_numpy=True
        )

        faiss.normalize_L2(claim_embedding)

        # Search for relevant evidence
        scores, indices = self.index.search(
            claim_embedding.astype("float32"),
            min(top_k, len(self.sentences))
        )

        results = []

        for score, idx in zip(scores[0], indices[0]):

            results.append({
                "evidence": self.sentences[idx],
                "similarity": float(score)
            })

        return results
