"""
Week 2 Client Project: Data Cleaning Script
-------------------------------------------
Demonstrates data structures (lists, tuples, dictionaries, sets), functions,
lambda expressions, recursion, and list comprehensions to clean raw customer
transaction records (removing duplicates, invalid entries, and normalizing fields).
"""


def remove_duplicates_preserve_order(records: list[dict], key: str) -> list[dict]:
    """Remove duplicate records based on a unique key while preserving order."""
    seen = set()
    unique_records = []
    for record in records:
        identifier = record.get(key)
        if identifier not in seen:
            seen.add(identifier)
            unique_records.append(record)
    return unique_records


def clean_transactions(raw_records: list[dict], min_amount: float = 0.0) -> list[dict]:
    """Clean transaction records: deduplicate, filter invalid amounts, normalize names."""
    deduped = remove_duplicates_preserve_order(raw_records, key="tx_id")

    # Filter out missing/invalid amounts and normalize customer names using list comprehension
    cleaned = [
        {
            "tx_id": rec["tx_id"],
            "customer": rec["customer"].strip().title(),
            "amount": round(float(rec["amount"]), 2),
            "category": rec["category"].strip().lower(),
        }
        for rec in deduped
        if rec.get("amount") is not None and float(rec["amount"]) > min_amount
    ]
    return sorted(cleaned, key=lambda r: r["amount"], reverse=True)


def main() -> None:
    raw_data = [
        {"tx_id": "T001", "customer": "  alice smith ", "amount": 120.5, "category": "Electronics"},
        {"tx_id": "T002", "customer": "bob jones", "amount": -15.0, "category": "Books"},
        {"tx_id": "T001", "customer": "alice smith", "amount": 120.5, "category": "Electronics"},
        {"tx_id": "T003", "customer": "CHARLIE BROWN", "amount": 45.99, "category": " Grocery "},
        {"tx_id": "T004", "customer": "diana prince", "amount": None, "category": "Clothing"},
        {"tx_id": "T005", "customer": "evan wright", "amount": 250.0, "category": "Electronics"},
    ]

    cleaned_data = clean_transactions(raw_data)
    print(f"Raw records count    : {len(raw_data)}")
    print(f"Cleaned records count: {len(cleaned_data)}")
    print("\nCleaned & Sorted Transactions:")
    for item in cleaned_data:
        print(f"  {item}")


if __name__ == "__main__":
    main()

