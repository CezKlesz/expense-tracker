import matplotlib.pyplot as plt

from expenses import load_expenses, filter_by_category, CATEGORIES


def _print_rows(rows: list) -> None:
    header = f"{'Data':<12} {'Kwota':>10} {'Kategoria':<18} {'Opis'}"
    print(header)
    print("-" * len(header))
    for row in rows:
        print(f"{row['date']:<12} {float(row['amount']):>9.2f}zł {row['category']:<18} {row['description']}")


def print_all_expenses() -> None:
    rows = load_expenses()
    if not rows:
        print("Brak wydatków.")
        return
    _print_rows(rows)


def print_by_category(category: str) -> None:
    rows = filter_by_category(category)
    if not rows:
        print(f"Brak wydatków w kategorii '{category}'.")
        return
    total = sum(float(r["amount"]) for r in rows)
    print(f"\nKategoria: {category}  ({len(rows)} wydatków, suma: {total:.2f}zł)\n")
    _print_rows(rows)


def plot_by_category() -> None:
    rows = load_expenses()
    if not rows:
        print("Brak wydatków do wyświetlenia.")
        return

    totals = {cat: 0.0 for cat in CATEGORIES}
    for r in rows:
        cat = r["category"] if r["category"] in totals else "inne"
        totals[cat] += float(r["amount"])

    categories = list(totals.keys())
    amounts = list(totals.values())
    colors = ["#4CAF50", "#2196F3", "#FF9800", "#9E9E9E"]

    fig, ax = plt.subplots(figsize=(8, 5))
    bars = ax.bar(categories, amounts, color=colors, width=0.5, edgecolor="white", linewidth=0.8)

    for bar, amt in zip(bars, amounts):
        if amt > 0:
            ax.text(
                bar.get_x() + bar.get_width() / 2,
                bar.get_height() + max(amounts) * 0.01,
                f"{amt:.2f} zł",
                ha="center", va="bottom", fontsize=10, fontweight="bold",
            )

    ax.set_title("Wydatki per kategoria", fontsize=14, fontweight="bold", pad=15)
    ax.set_ylabel("Kwota (zł)", fontsize=11)
    ax.set_ylim(0, max(amounts) * 1.18 if any(amounts) else 1)
    ax.spines[["top", "right"]].set_visible(False)
    ax.yaxis.grid(True, linestyle="--", alpha=0.5)
    ax.set_axisbelow(True)

    plt.tight_layout()
    plt.show()


def print_total() -> None:
    rows = load_expenses()
    if not rows:
        print("Brak wydatków.")
        return

    total = sum(float(r["amount"]) for r in rows)
    by_category: dict = {}
    for r in rows:
        by_category[r["category"]] = by_category.get(r["category"], 0.0) + float(r["amount"])

    print(f"\nŁączna suma: {total:.2f}zł  ({len(rows)} wydatków)\n")
    print(f"{'Kategoria':<20} {'Suma':>10}")
    print("-" * 32)
    for cat, amt in sorted(by_category.items(), key=lambda x: x[1], reverse=True):
        print(f"{cat:<20} {amt:>9.2f}zł")
