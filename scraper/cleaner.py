import json
from bs4 import BeautifulSoup
from pathlib import Path
from tqdm import tqdm

# Paths
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
INPUT_FILE = DATA_DIR / "raw_products.json"
OUTPUT_FILE = DATA_DIR / "clean_products.json"

# Load raw products
with open(INPUT_FILE, "r", encoding="utf-8") as f:
    products = json.load(f)

cleaned_products = []

for product in tqdm(products):
    # Clean description
    # Clean description
    raw_desc = product.get("description") or ""
    clean_desc = BeautifulSoup(raw_desc, "html.parser").get_text(separator=" ", strip=True)


    # Extract sizes from variants (option2)
    sizes = []
    for variant in product.get("variants", []):
        size = variant.get("option2")
        if size:
            sizes.append(size)
    
    # Extract price (take first variant price)
    price_str = None
    for variant in product.get("variants", []):
        if variant.get("price"):
            price_str = variant.get("price")
            break
    price = float(price_str) if price_str else None

    # Combined text for embeddings
    combined_text = f"{product.get('name')}. {clean_desc}. Sizes: {', '.join(sizes)}. Price: {price} EGP."

    # Save cleaned product
    cleaned_products.append({
        "id": product.get("id"),
        "name": product.get("name"),
        "description": clean_desc,
        "sizes": sizes,
        "price": price,
        "combined_text": combined_text,
        "images": product.get("images", []),
        "handle": product.get("handle"),
    })

# Save cleaned products
with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
    json.dump(cleaned_products, f, indent=4, ensure_ascii=False)

print(f"Cleaned {len(cleaned_products)} products. Saved to {OUTPUT_FILE}")
