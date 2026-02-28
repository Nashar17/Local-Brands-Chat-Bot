import requests
import json
from tqdm import tqdm
from pathlib import Path

BASE_URL = "https://gonative.eg/collections/all/products.json"

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
OUTPUT_FILE = DATA_DIR / "raw_products.json"

DATA_DIR.mkdir(exist_ok=True)


def fetch_products():
    print("Fetching products from Shopify JSON endpoint...")

    response = requests.get(BASE_URL)

    if response.status_code != 200:
        raise Exception(f"Failed to fetch data: {response.status_code}")

    data = response.json()
    return data.get("products", [])


def normalize_product(product):
    normalized = {
        "id": product.get("id"),
        "name": product.get("title"),
        "description": product.get("body_html"),
        "vendor": product.get("vendor"),
        "product_type": product.get("product_type"),
        "created_at": product.get("created_at"),
        "handle": product.get("handle"),
        "variants": [],
        "images": []
    }

    # Extract variants (sizes, price, availability)
    for variant in product.get("variants", []):
        normalized["variants"].append({
            "variant_id": variant.get("id"),
            "price": variant.get("price"),
            "available": variant.get("available"),
            "option1": variant.get("option1"),  # often size
            "option2": variant.get("option2"),
            "option3": variant.get("option3")
        })

    # Extract images
    for image in product.get("images", []):
        normalized["images"].append(image.get("src"))

    return normalized


def main():
    products = fetch_products()

    print(f"Found {len(products)} products")

    normalized_products = []

    for product in tqdm(products):
        normalized_products.append(normalize_product(product))

    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        json.dump(normalized_products, f, indent=4, ensure_ascii=False)

    print("Products saved successfully!")


if __name__ == "__main__":
    main()
