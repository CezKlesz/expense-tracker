from expenses import add_expense, CATEGORIES
from reports import print_all_expenses, print_total, print_by_category, plot_by_category

MENU = """
=== Tracker wydatków ===
1. Dodaj wydatek
2. Wyświetl wszystkie wydatki
3. Filtruj po kategorii
4. Podsumowanie i suma
5. Wykres słupkowy
6. Wyjście
"""


def prompt_add() -> None:
    try:
        amount = float(input("Kwota (zł): ").replace(",", "."))
    except ValueError:
        print("Nieprawidłowa kwota.")
        return
    if amount <= 0:
        print("Kwota musi być większa od zera.")
        return

    cats = ", ".join(CATEGORIES)
    category = input(f"Kategoria ({cats}): ").strip().lower() or "inne"
    if category not in CATEGORIES:
        print(f"Nieznana kategoria '{category}', zapisuję jako 'inne'.")
        category = "inne"

    description = input("Opis: ").strip()
    add_expense(amount, category, description)
    print(f"Dodano: {amount:.2f}zł  [{category}]  {description}")


def prompt_filter() -> None:
    cats = ", ".join(CATEGORIES)
    print(f"Dostępne kategorie: {cats}")
    category = input("Wybierz kategorię: ").strip().lower()
    if category not in CATEGORIES:
        print(f"Nieznana kategoria '{category}'.")
        return
    print()
    print_by_category(category)


def main() -> None:
    while True:
        print(MENU)
        choice = input("Wybierz opcję: ").strip()
        if choice == "1":
            prompt_add()
        elif choice == "2":
            print()
            print_all_expenses()
        elif choice == "3":
            prompt_filter()
        elif choice == "4":
            print_total()
        elif choice == "5":
            plot_by_category()
        elif choice == "6":
            print("Do widzenia!")
            break
        else:
            print("Nieznana opcja, spróbuj ponownie.")


if __name__ == "__main__":
    main()
