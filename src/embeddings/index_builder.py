import json
from typing import List, Dict

import numpy as np
import faiss
import ollama
from tqdm import tqdm

from src.core.config import (
    CLEAN_PRODUCTS_PATH,
    FAISS_INDEX_PATH,
    METADATA_PATH,
    EMBEDDING_MODEL,
)


class FAISSIndexBuilder:
    def __init__(self):
        self.input_file = CLEAN_PRODUCTS_PATH
        self.index_output = FAISS_INDEX_PATH
        self.metadata_output = METADATA_PATH
        self.embedding_model = EMBEDDING_MODEL

    def load_products(self) -> List[Dict]:
        with open(self.input_file, "r", encoding="utf-8") as f:
            return json.load(f)

    def generate_embeddings(self, products: List[Dict]):
        embeddings = []
        metadata = []

        print("Generating embeddings for each product...")

        for product in tqdm(products):
            text = product["combined_text"]

            response = ollama.embeddings(
                model=self.embedding_model,
                prompt=text
            )

            emb = np.array(response["embedding"], dtype="float32")
            embeddings.append(emb)

            metadata.append({
                "id": product["id"],
                "name": product["name"],
                "handle": product["handle"],
                "price": product["price"]
            })

        return np.vstack(embeddings), metadata

    def build_index(self, embedding_matrix: np.ndarray):
        dim = embedding_matrix.shape[1]
        index = faiss.IndexFlatL2(dim)
        index.add(embedding_matrix)
        return index

    def save(self, index, metadata):
        faiss.write_index(index, str(self.index_output))

        with open(self.metadata_output, "w", encoding="utf-8") as f:
            json.dump(metadata, f, indent=4, ensure_ascii=False)

        print("FAISS index and metadata saved successfully!")

    def build(self):
        products = self.load_products()
        embedding_matrix, metadata = self.generate_embeddings(products)
        index = self.build_index(embedding_matrix)
        self.save(index, metadata)
