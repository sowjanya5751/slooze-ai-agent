# agent/retriever.py
import faiss
import numpy as np
import os
import pickle

class VectorStore:
    def __init__(self, dim, index_path="vector_store/index.faiss", meta_path="vector_store/meta.pkl"):
        self.dim = dim
        self.index_path = index_path
        self.meta_path = meta_path

        os.makedirs("vector_store", exist_ok=True)

        try:
            if os.path.exists(self.index_path) and os.path.exists(self.meta_path):
                self.index = faiss.read_index(self.index_path)
                with open(self.meta_path, "rb") as f:
                    self.texts = pickle.load(f)
            else:
                raise Exception("No valid index")

        except Exception:
            self.index = faiss.IndexFlatL2(dim)
            self.texts = []

    def add(self, embeddings, texts):
        embeddings = np.array(embeddings).astype("float32")
        self.index.add(embeddings)
        self.texts.extend(texts)
        self._save()

    def search(self, query_embedding, k=4):
        query_embedding = np.array(query_embedding).astype("float32")
        distances, indices = self.index.search(query_embedding, k)
        results = []
        for idx in indices[0]:
            if idx < len(self.texts):
                results.append(self.texts[idx])
        return results

    def _save(self):
        faiss.write_index(self.index, self.index_path)
        with open(self.meta_path, "wb") as f:
            pickle.dump(self.texts, f)