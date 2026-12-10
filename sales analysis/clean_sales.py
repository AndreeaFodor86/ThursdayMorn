import csv
import re
from datetime import datetime
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent
SOURCE_FILE = BASE_DIR / "messy_sales.csv"
OUTPUT_FOLDER = Path(r"C:\Users\Admin\OneDrive - QA Tenancies\CleanedFolder")
OUTPUT_FILE = OUTPUT_FOLDER / "cleaned_sales.csv"

FIELDNAMES = [
    "Date",
    "Order_ID",
    "Region",
    "Salesperson",
    "Product",
    "Category",
    "Quantity",
    "Unit_Price",
]

NUMBER_WORDS = {
    "zero": "0",
    "one": "1",
    "two": "2",
    "three": "3",
    "four": "4",
    "five": "5",
    "six": "6",
    "seven": "7",
    "eight": "8",
    "nine": "9",
    "ten": "10",
}

PRODUCT_CATEGORIES = {
    "Laptop Stand": "Accessories",
    "Wireless Mouse": "Accessories",
    "USB-C Dock": "Hardware",
    "Webcam": "Hardware",
    "Headset": "Accessories",
}


def clean_text(value):
    return re.sub(r"\s+", " ", value or "").strip()


def title_case(value):
    value = clean_text(value)
    if not value:
        return ""

    if value.upper() in {"USB-C DOCK"}:
        return "USB-C Dock"
    return value.title()


def clean_date(value):
    value = clean_text(value)
    if not value:
        return ""

    for date_format in ("%Y-%m-%d", "%d/%m/%Y", "%d-%m-%Y"):
        try:
            return datetime.strptime(value, date_format).strftime("%Y-%m-%d")
        except ValueError:
            pass
    return value


def clean_quantity(value):
    value = clean_text(value).lower()
    if not value:
        return ""
    return NUMBER_WORDS.get(value, value)


def clean_price(value):
    value = clean_text(value).replace("£", "").replace("$", "")
    if not value:
        return ""

    try:
        return f"{float(value):.2f}"
    except ValueError:
        return value


def clean_row(row):
    cleaned = {
        "Date": clean_date(row.get("Date")),
        "Order_ID": clean_text(row.get("Order_ID")).upper(),
        "Region": title_case(row.get("Region")),
        "Salesperson": title_case(row.get("Salesperson")),
        "Product": title_case(row.get("Product")),
        "Category": title_case(row.get("Category")),
        "Quantity": clean_quantity(row.get("Quantity")),
        "Unit_Price": clean_price(row.get("Unit_Price")),
    }

    if not cleaned["Category"]:
        cleaned["Category"] = PRODUCT_CATEGORIES.get(cleaned["Product"], "")

    return cleaned


def main():
    if not SOURCE_FILE.exists():
        raise FileNotFoundError(f"Source file not found: {SOURCE_FILE}")

    OUTPUT_FOLDER.mkdir(parents=True, exist_ok=True)

    with SOURCE_FILE.open("r", newline="", encoding="utf-8-sig") as source:
        reader = csv.DictReader(source)
        cleaned_rows = []
        seen_rows = set()

        for row in reader:
            cleaned = clean_row(row)
            row_key = tuple(cleaned[field] for field in FIELDNAMES)
            if row_key in seen_rows:
                continue
            seen_rows.add(row_key)
            cleaned_rows.append(cleaned)

    with OUTPUT_FILE.open("w", newline="", encoding="utf-8") as destination:
        writer = csv.DictWriter(destination, fieldnames=FIELDNAMES)
        writer.writeheader()
        writer.writerows(cleaned_rows)

    print(f"Created {OUTPUT_FILE}")


if __name__ == "__main__":
    main()
