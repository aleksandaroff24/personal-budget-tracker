import json
from models import Transaction

transactions = []

def save_transactions():
    data = []

    for transaction in transactions:
        data.append({
            "title": transaction.title,
            "amount": transaction.amount,
            "category": transaction.category,
            "transaction_type": transaction.transaction_type
        })

    with open("transactions.json", "w", encoding="utf-8") as file:
        json.dump(data, file, ensure_ascii=False, indent=4)

def load_transactions():
    try:
        with open("transactions.json", "r", encoding="utf-8") as file:
            data = json.load(file)

            for item in data:
                transaction = Transaction(
                    item["title"],
                    item["amount"],
                    item["category"],
                    item["transaction_type"]
                )

                transactions.append(transaction)

    except FileNotFoundError:
        pass

def add_transaction(transaction_type):
    title = input("Име: ")
    amount = float(input("Сума: "))
    category = input("Категория: ")

    transaction = Transaction(title, amount, category, transaction_type)
    transactions.append(transaction)
    save_transactions()

    print("Транзакцията е добавена успешно.")


def show_transactions():
    if not transactions:
        print("Няма добавени транзакции.")
        return

    for transaction in transactions:
        print(transaction.display_info())


def show_balance():
    balance = 0

    for transaction in transactions:
        if transaction.is_income():
            balance += transaction.amount
        else:
            balance -= transaction.amount

    print(f"Текущ баланс: {balance:.2f} лв.")


def search_by_category():
    category = input("Въведи категория: ")
    found = False

    for transaction in transactions:
        if transaction.category.lower() == category.lower():
            print(transaction.display_info())
            found = True

    if not found:
        print("Няма транзакции в тази категория.")


def sort_by_amount():
    sorted_transactions = sorted(transactions, key=lambda transaction: transaction.amount)

    for transaction in sorted_transactions:
        print(transaction.display_info())



load_transactions()
while True:
    print("\n--- Personal Budget Tracker ---")
    print("1. Добави приход")
    print("2. Добави разход")
    print("3. Покажи всички транзакции")
    print("4. Покажи баланс")
    print("5. Търси по категория")
    print("6. Сортирай по сума")
    print("7. Изход")

    choice = input("Избери опция: ")

    if choice == "1":
        add_transaction("income")
    elif choice == "2":
        add_transaction("expense")
    elif choice == "3":
        show_transactions()
    elif choice == "4":
        show_balance()
    elif choice == "5":
        search_by_category()
    elif choice == "6":
        sort_by_amount()
    elif choice == "7":
        print("Край на програмата.")
        break
    else:
        print("Невалидна опция.")