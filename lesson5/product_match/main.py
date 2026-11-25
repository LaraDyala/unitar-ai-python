# main.py – ПОКАЗ: запускає зіставлення, ловить ReportError, друкує звіт і попередження.
from app import config
from app.data_loader import load_rows
from app.exceptions import ReportError
from app.matcher import match_products


def main():
    try:
        catalog, catalog_warnings = load_rows(config.CATALOG_FILE, "code")
        competitor, competitor_warnings = load_rows(config.COMPETITOR_FILE, "comp_code")
    except ReportError as error:
        print(f"Помилка: {error}")
        return

    matched, unmatched = match_products(catalog, competitor)

    print(f"Знайдено {len(matched)} з {len(competitor)} товарів конкурента")
    for m in matched:
        print(f"  {m['code']}: у нас {m['our_price']}, у конкурента {m['comp_price']} ({m['diff_pct']:+} %)")

    print(f"Не знайдено: {len(unmatched)}")
    for u in unmatched:
        print(f"  {u['code']}: {u['name']} за {u['price']}")

    print(f"Попередження: {len(catalog_warnings) + len(competitor_warnings)}")
    for w in catalog_warnings + competitor_warnings:
        print(f"  {w}")


if __name__ == "__main__":
    main()