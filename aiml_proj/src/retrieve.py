import numpy as np
from sentence_transformers import SentenceTransformer

model = SentenceTransformer("all-MiniLM-L6-v2")

def retrieve_similar_rules(user_clause, rules, embeddings, top_k=5):
    clause_emb = model.encode(user_clause, normalize_embeddings=True)
    sims = embeddings @ clause_emb  

    top_idx = np.argsort(sims)[-top_k:][::-1]

    results = []
    for i in top_idx:
        results.append({
            "rule": rules[i],
            "similarity": float(sims[i])
        })

    return results
