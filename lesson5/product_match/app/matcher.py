# app/matcher.py – ЛОГІКА: зіставляє товари конкурента з нашим каталогом. Без print і open.


def normalize_code(code):
    """Приводить код до одного вигляду: " kv 1020 " -> "KV-1020".

    Кроки: прибрати пробіли по краях, великі літери, пробіл всередині замінити на "-".
    """
    code = code.strip().upper().replace(" ", "-")
    return code


def match_products(catalog, competitor):
    """Повертає (matched, unmatched).

    matched   – список словників: code, our_name, comp_name, our_price, comp_price, diff_pct
    unmatched – список словників конкурента, для яких коду немає в каталозі
    """
    catalog_by_code = {}
    for product in catalog:
        catalog_by_code[normalize_code(product["code"])] = product

    matched = []
    unmatched = []

    for item in competitor:
        code = normalize_code(item["code"])
        if code in catalog_by_code:
            our = catalog_by_code[code]
            diff_pct = (item["price"] - our["price"]) / our["price"] * 100
            matched.append({
                "code": code,
                "our_name": our["name"],
                "comp_name": item["name"],
                "our_price": our["price"],
                "comp_price": item["price"],
                "diff_pct": round(diff_pct, 1),
            })
        else:
            unmatched.append(item)

    return matched, unmatched