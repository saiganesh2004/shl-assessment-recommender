import faiss
import pickle
from sentence_transformers import SentenceTransformer

model = SentenceTransformer("all-MiniLM-L6-v2")
index = faiss.read_index("data/index.faiss")
meta = pickle.load(open("data/meta.pkl", "rb"))

def recommend(query, k=10):
    q_emb = model.encode([query])
    _, idx = index.search(q_emb, k)
    return meta.iloc[idx[0]].to_dict(orient="records")
