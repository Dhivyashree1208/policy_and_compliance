from sentence_transformers import SentenceTransformer
import pickle

def embed_rules(rules):
    model = SentenceTransformer("all-MiniLM-L6-v2")
    texts = [r["text"] for r in rules]
    embeddings = model.encode(texts, normalize_embeddings=True)
    return embeddings
