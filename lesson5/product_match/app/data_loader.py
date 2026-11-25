# app/data_loader.py – ДАНІ: читає CSV і перевіряє кожен рядок.
import csv

from app.exceptions import DataFileError, InvalidRowError


def parse_row(row, code_column):
    """Перетворює один рядок CSV (словник) на {"code": ..., "name": ..., "price": ...}.

    Піднімає InvalidRowError, якщо ціна не число, немає стовпця,
    код порожній або ціна від'ємна.
    """
    try:
        code = row[code_column].strip()
        name = row["name"]
        price = float(row["price"])
    except (ValueError, KeyError) as error:
        raise InvalidRowError(f"Поганий рядок {row}: {error}") from error

    if code == "":
        raise InvalidRowError(f"Порожній код: {row}")
    if price < 0:
        raise InvalidRowError(f"Від'ємна ціна {price} у товару {code}")

    return {"code": code, "name": name, "price": price}
    

 
    
def load_rows(path, code_column):
    """Читає CSV. Повертає (good_rows, warnings).
    
        Поганий рядок пропускає і додає текст у warnings.
        Немає файлу -> DataFileError.
        """
      
    good_rows = []
    warnings = []

    try:
        file = open(path, encoding="utf-8")
    except FileNotFoundError as error:
        raise DataFileError(f"Файл не знайдено: {path}") from error

    with file:
        reader = csv.DictReader(file)
        for row in reader:
            try:
                good_rows.append(parse_row(row, code_column))
            except InvalidRowError as error:
                warnings.append(str(error))

    return good_rows, warnings