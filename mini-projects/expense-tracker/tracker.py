import csv
from pathlib import Path

DATA_PATH = Path(__file__).parent / "data" / "expenses_sample.csv"
FIELDNAMES = ["date", "category", "amount_azn", "payment_method", "note"]
MONTHLY_LIMIT = 350.0


def load_expenses(path=DATA_PATH):
    if not path.exists():
        return []
    records = []
    with path.open("r", encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        for row in reader:
            records.append(
                {
                    "date": row["date"].strip(),
                    "category": row["category"].strip(),
                    "amount_azn": float(row["amount_azn"]),
                    "payment_method": row["payment_method"].strip().lower(),
                    "note": (row.get("note") or "").strip(),
                }
            )
    return records


def save_expense(record, path=DATA_PATH):
    path.parent.mkdir(parents=True, exist_ok=True)
    file_exists = path.exists()
    with path.open("a", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDNAMES)
        if not file_exists:
            writer.writeheader()
        writer.writerow(
            {
                "date": record["date"],
                "category": record["category"],
                "amount_azn": f"{record['amount_azn']:.2f}",
                "payment_method": record["payment_method"],
                "note": record["note"],
            }
        )


def category_totals(records, month=None):
    filtered = [r for r in records if month is None or r["date"].startswith(month)]
    categories = sorted({r["category"] for r in filtered})
    return {
        cat: round(sum(r["amount_azn"] for r in filtered if r["category"] == cat), 2)
        for cat in categories
    }


def print_summary(records, month=None):
    totals = category_totals(records, month=month)
    label = month if month else "all months"
    if not totals:
        print(f"No expenses found for {label}.")
        return

    grand_total = sum(totals.values())
    print(f"\nExpense summary ({label})")
    print("-" * 34)
    for cat, amount in sorted(totals.items(), key=lambda item: item[1], reverse=True):
        share = (amount / grand_total) * 100
        print(f"{cat:<16} {amount:>7.2f} AZN ({share:4.1f}%)")
    print("-" * 34)
    print(f"{'Total':<16} {grand_total:>7.2f} AZN")

    if month and grand_total > MONTHLY_LIMIT:
        over = grand_total - MONTHLY_LIMIT
        print(f"Warning: monthly limit ({MONTHLY_LIMIT:.2f} AZN) exceeded by {over:.2f} AZN.")
    elif month:
        left = MONTHLY_LIMIT - grand_total
        print(f"Within budget: {left:.2f} AZN remaining.")


def prompt_new_expense():
    date = input("Date (YYYY-MM-DD): ").strip()
    if len(date) != 10 or date[4] != "-" or date[7] != "-":
        print("Invalid date format. Use YYYY-MM-DD.")
        return None

    category = input("Category (e.g. Groceries, Transport): ").strip().title()
    if not category:
        print("Category cannot be empty.")
        return None

    raw_amount = input("Amount (AZN): ").strip()
    try:
        amount = float(raw_amount)
    except ValueError:
        print("Amount must be a number.")
        return None
    if amount <= 0:
        print("Amount must be greater than zero.")
        return None

    payment_method = input("Payment method (card/cash): ").strip().lower() or "card"
    if payment_method not in {"card", "cash"}:
        print("Payment method must be 'card' or 'cash'.")
        return None

    note = input("Note (optional): ").strip()
    return {
        "date": date,
        "category": category,
        "amount_azn": amount,
        "payment_method": payment_method,
        "note": note,
    }


def main():
    records = load_expenses()
    print(f"Loaded {len(records)} expense records from {DATA_PATH.name}.")

    while True:
        print("\n1. Summary (all months)")
        print("2. Summary (by month)")
        print("3. Add expense")
        print("4. Exit")
        choice = input("Choose an option: ").strip()

        if choice == "1":
            print_summary(records)
        elif choice == "2":
            month = input("Enter month (YYYY-MM): ").strip()
            print_summary(records, month=month)
        elif choice == "3":
            record = prompt_new_expense()
            if record is None:
                continue
            save_expense(record)
            records.append(record)
            print(f"Saved: {record['category']} - {record['amount_azn']:.2f} AZN on {record['date']}.")
        elif choice == "4":
            break
        else:
            print("Enter a number from 1 to 4.")


if __name__ == "__main__":
    main()
