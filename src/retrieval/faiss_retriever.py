import json
from typing import List, Dict

import faiss
import numpy as np

from src.core.config import FAISS_INDEX_PATH, METADATA_PATH, TOP_K


class FAISSRetriever:
    def __init__(self):
        self.index = self._load_index()
        self.metadata = self._load_metadata()

    def _load_index(self):
        return faiss.read_index(str(FAISS_INDEX_PATH))

    def _load_metadata(self):
        with open(METADATA_PATH, "r", encoding="utf-8") as f:
            return json.load(f)

    def retrieve(self, query_embedding: np.ndarray, top_k: int = TOP_K) -> List[Dict]:
        distances, indices = self.index.search(query_embedding, top_k)
        return [self.metadata[i] for i in indices[0]]
