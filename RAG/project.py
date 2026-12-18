
from google import genai
import numpy as np

client = genai.Client()

documents = [
    "Refund requests are allowed within 7 days.",
    "Python classes happen Monday to Friday.",
    "Students get 3 interview opportunities.",
    "Course access is available for 6 months."
]

question = "What is the duration of course availability"

document_vectors = []

# Generate embeddings for documents
for document in documents:
    result = client.models.embed_content(
        model="gemini-embedding-001",
        contents=document
    )

    vector = result.embeddings[0].values
    document_vectors.append(vector)

# Generate embedding for question
question_result = client.models.embed_content(
    model="gemini-embedding-001",
    contents=question
)

question_vector = question_result.embeddings[0].values


# Cosine similarity function

def cosine_similarity(a, b):
    a = np.array(a)
    b = np.array(b)

    return np.dot(a, b) / (
        np.linalg.norm(a) * np.linalg.norm(b)
    )
scores = []

for document, vector in zip(documents, document_vectors):
    score = cosine_similarity(
        question_vector,
        vector
    )
    scores.append(score) 
#. Retrieve best chunk

best_indext = np.argmax(scores)

best_document = documents[best_indext]


print("Retrieved Context:")
print(best_document)

# 5. send retrieved chunk to LLM 

prompt = f"""
Answer the question using only text context below.

Context:
{best_document}

Question:
{question}
"""

# 6. Generate  final answer 

response = client.models.generate_content(
    model="gemini-3.6-flash",
    contents=prompt
)

print("\nFinal Answer:")
print(response.text)