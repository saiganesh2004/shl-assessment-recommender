import pandas as pd
import faiss
from sentence_transformers import SentenceTransformer
import pickle

df = pd.read_csv("data/shl_catalog.csv")
model = SentenceTransformer("all-MiniLM-L6-v2")

embeddings = model.encode(df["description"].tolist())
index = faiss.IndexFlatL2(embeddings.shape[1])
index.add(embeddings)

faiss.write_index(index, "data/index.faiss")
pickle.dump(df, open("data/meta.pkl", "wb"))
