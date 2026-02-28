from pathlib import Path
from src.embeddings.index_builder import FAISSIndexBuilder

BASE_DIR = Path(__file__).resolve().parent.parent.parent
DATA_DIR = BASE_DIR / "data"

builder = FAISSIndexBuilder(
    input_file=DATA_DIR / "clean_products.json",
    index_output=DATA_DIR / "products.index",
    metadata_output=DATA_DIR / "products_meta.json",
)

builder.build()
