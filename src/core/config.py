from pathlib import Path


# ---------------- Base Paths ----------------
BASE_DIR = Path(__file__).resolve().parent.parent.parent
DATA_DIR = BASE_DIR / "data"

# ---------------- Data Files ----------------
CLEAN_PRODUCTS_PATH = DATA_DIR / "clean_products.json"
FAISS_INDEX_PATH = DATA_DIR / "products.index"
METADATA_PATH = DATA_DIR / "products_meta.json"

# ---------------- Models ----------------
EMBEDDING_MODEL = "nomic-embed-text"
CHAT_MODEL = "llama2"

# ---------------- Retrieval ----------------
TOP_K = 3

# ---------------- Product URL ----------------
BASE_PRODUCT_URL = "https://gonative.eg/products/"
