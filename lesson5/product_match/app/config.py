# app/config.py – шляхи проєкту через pathlib: BASE_DIR і DATA_FILE.
from pathlib import Path

# config.py лежить у app/, тож корінь проєкту на рівень вище:
# .resolve() – повний шлях до цього файлу
# .parent    – product_match\app
# .parent    – product_match  ← корінь
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
CATALOG_FILE = DATA_DIR / "our_catalog.csv"
COMPETITOR_FILE = DATA_DIR / "competitor.csv"
