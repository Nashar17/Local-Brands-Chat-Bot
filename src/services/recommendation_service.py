import re
from typing import List, Dict, Optional

from src.embeddings.embedding_model import EmbeddingModel
from src.retrieval.faiss_retriever import FAISSRetriever
from src.core.config import CHAT_MODEL, BASE_PRODUCT_URL
import ollama


class RecommendationService:
    
    CATEGORY_MAP = {
        "t-shirt": ["t-shirt", "t shirt", "tshirt", "tee"],
        "jeans": ["jeans", "denim"],
        "dress": ["dress"],
        "sweatshirt": ["sweatshirt", "hoodie"],
    }

    def __init__(self):
        self.embedding_model = EmbeddingModel()
        self.retriever = FAISSRetriever()
        self.chat_model = CHAT_MODEL

    # ---------------- Price Extraction ----------------
    def _extract_price_limit(self, query: str) -> Optional[float]:
        pattern = r"(under|less than|below|cheaper than)\s+(\d+)"
        match = re.search(pattern, query.lower())

        if match:
            return float(match.group(2))

        return None

    # ---------------- Category Detection ----------------
    def _extract_category_keyword(self, query: str):
        query = query.lower()

        for main_category, variations in self.CATEGORY_MAP.items():
            for variant in variations:
                if variant in query:
                    return main_category

        return None

    # ---------------- Build Product URLs ----------------
    def _attach_product_urls(self, products: List[Dict]) -> List[Dict]:
        for product in products:
            product["url"] = f"{BASE_PRODUCT_URL}{product['handle']}"
        return products

    # ---------------- Build Prompt ----------------
    def _build_prompt(self, query: str, products: List[Dict]) -> str:
        context = "\n".join(
            [
                f"Product: {p['name']}, Price: {p['price']} EGP, URL: {p['url']}"
                for p in products
            ]
        )

        prompt = f"""
You are an AI shopping assistant for GoNative.

User question:
{query}

Available products:
{context}

Give a helpful recommendation.
If the exact item does not exist, suggest the closest alternatives.
Always mention the product name and its URL.
"""
        return prompt

    # ---------------- LLM Response ----------------
    def _generate_response(self, prompt: str) -> str:
        response = ollama.chat(
            model=self.chat_model,
            messages=[{"role": "user", "content": prompt}]
        )

        return response["message"]["content"]

    # ---------------- Main Recommendation Logic ----------------
    def recommend(self, query: str) -> Dict:
        # 1️ Extract price constraint (if any)
        price_limit = self._extract_price_limit(query)

        # 2️ Generate embedding
        query_embedding = self.embedding_model.embed(query)

        # 3️ Retrieve semantically similar products
        retrieved_products = self.retriever.retrieve(query_embedding)

        # 4️ Category validation
        category_keyword = self._extract_category_keyword(query)

        if category_keyword:
            category_matches = []
          
            for p in retrieved_products:
                product_name = p.get("name", "").lower()

                for variant in self.CATEGORY_MAP[category_keyword]:
                    if variant in product_name:
                        category_matches.append(p)
                        break

            if len(category_matches) == 0:
                return {
                    "message": f"Currently, we do not have {category_keyword} in our catalog."
                }

            retrieved_products = category_matches

        # 5️ Apply price filtering if needed
        filtered_products = retrieved_products

        if price_limit is not None:
            filtered_products = [
                p for p in retrieved_products if p["price"] <= price_limit
            ]

        # 6️ Attach URLs
        filtered_products = self._attach_product_urls(filtered_products)

        # 7️ Handle no matching products under price constraint
        if price_limit is not None and len(filtered_products) == 0:
            fallback_products = self._attach_product_urls(retrieved_products)

            return {
                "message": f"There are no products under {price_limit} EGP. Here are the closest available options.",
                "retrieved_products": fallback_products,
            }

        # 8️ Build prompt and generate LLM answer
        prompt = self._build_prompt(query, filtered_products)
        recommendation = self._generate_response(prompt)

        return {
            "recommendation": recommendation,
            "retrieved_products": filtered_products,
        }

