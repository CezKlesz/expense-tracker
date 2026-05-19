import csv
import os
from datetime import date

CSV_PATH = os.path.join(os.path.dirname(__file__), "data", "expenses.csv")
FIELDNAMES = ["date", "amount", "category", "description"]


def _ensure_file():
    os.makedirs(os.path.dirname(CSV_PATH), exist_ok=True)
    if not os.path.exists(CSV_PATH):
        with open(CSV_PATH, "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=FIELDNAMES)
            writer.writeheader()


def add_expense(amount: float, category: str, description: str) -> None:
    _ensure_file()
    with open(CSV_PATH, "a", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDNAMES)
        writer.writerow({
            "date": date.today().isoformat(),
            "amount": f"{amount:.2f}",
            "category": category.strip(),
            "description": description.strip(),
        })


CATEGORIES = ["jedzenie", "transport", "rozrywka", "inne"]


def load_expenses() -> list:
    _ensure_file()
    with open(CSV_PATH, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def filter_by_category(category: str) -> list:
    return [r for r in load_expenses() if r["category"].lower() == category.lower()]
