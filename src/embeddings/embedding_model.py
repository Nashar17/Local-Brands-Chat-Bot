import numpy as np
import ollama

from src.core.config import EMBEDDING_MODEL


class EmbeddingModel:
    def __init__(self, model_name: str = EMBEDDING_MODEL):
        self.model_name = model_name

    def embed(self, text: str) -> np.ndarray:
        response = ollama.embeddings(
            model=self.model_name,
            prompt=text
        )

        embedding = np.array(response["embedding"], dtype="float32")
        return embedding.reshape(1, -1)
