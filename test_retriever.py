
from evidence_retriever import EvidenceRetriever

# Sample document sentences
document = [
    "Python was created by Guido van Rossum.",
    "Python was first released in 1991.",
    "Java was developed by James Gosling.",
    "Machine learning is a branch of artificial intelligence.",
    "FAISS is used for efficient similarity search."
]

# Create the evidence retriever
retriever = EvidenceRetriever()

# Build the search index
retriever.build_index(document)

# Claim to verify
claim = "Python was first released in 1991."

# Retrieve relevant evidence
results = retriever.retrieve(claim, top_k=3)

# Display results
print("\nCLAIM:")
print(claim)

print("\nRETRIEVED EVIDENCE:")

for result in results:
    print("\nEvidence:", result["evidence"])
    print("Similarity:", round(result["similarity"], 4))
