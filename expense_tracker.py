from datetime import date
import json

print("====================================")
print("       PERSONAL EXPENSE TRACKER")
print("====================================")

#transactions = []
try:
    with open("transactions.json", "r") as file:
        transactions = json.load(file)
except FileNotFoundError:
    transactions = []

def save_data():
    with open("transactions.json", "w") as file:
        json.dump(transactions, file, indent=4)

income_categories = {
    1: "Salary",
    2: "Freelancing",
    3: "Business",
    4: "Gift",
    5: "Other"
}

expense_categories = {
    1: "Food",
    2: "Transport",
    3: "Bills",
    4: "Shopping",
    5: "Education",
    6: "Health",
    7: "Other"
}

while True:

    print("\n  1. Add Income")
    print("  2. Add Expense")
    print("  3. View All Transactions")
    print("  4. View Expense Summary")
    print("  5. Monthly Report")
    print("  6. Delete Transaction")
    print("  7. Exit")

    try:
        number = int(input("Enter the number: "))
    except ValueError:
        print("Please enter a number!")
        continue

    if number == 1:

        print("\n========== ADD INCOME ==========")

        try:
            amount = float(input("Enter amount: "))
        except ValueError:
            print("Please enter a number!")
            continue

        if amount <= 0:
            print("Please enter more than zero amount")
            continue

        print("\nSelect Category:")
        for key, value in income_categories.items():
            print(f"{key}. {value}")

        try:
            category = int(input("Enter Category: "))
        except ValueError:
            print("Please enter a correct number!")
            continue

        if category not in income_categories:
            print("Invalid category!")
            continue

        description = input("Enter the description: ")

        item = {
            "type": "income",
            "amount": amount,
            "category": income_categories[category],
            "description": description,
            "date": str(date.today())
        }

        transactions.append(item)
        print("Income added successfully!")

    elif number == 2:

        print("\n========== ADD EXPENSE ==========")

        try:
            expense_amount = float(input("Enter amount: "))
        except ValueError:
            print("Please enter a number!")
            continue

        if expense_amount <= 0:
            print("Please enter more than zero amount")
            continue

        print("\nSelect Category:")
        for key, value in expense_categories.items():
            print(f"{key}. {value}")

        try:
            expense_category = int(input("Enter Category: "))
        except ValueError:
            print("Please enter a correct number!")
            continue

        if expense_category not in expense_categories:
            print("Invalid category!")
            continue

        description = input("Enter the description: ")

        item = {
            "type": "expense",
            "amount": expense_amount,
            "category": expense_categories[expense_category],
            "description": description,
            "date": str(date.today())
        }

        transactions.append(item)
        print("Expense added successfully!")

    elif number == 3:

        print("\n========== ALL TRANSACTIONS ==========")

        if len(transactions) == 0:
            print("No transactions yet!")
        else:
            for index, item in enumerate(transactions, start=1):
                print(f"{index}. [{item['date']}] {item['type'].upper():8} | {item['category']:12} | Rs. {item['amount']:,.2f} | {item['description']}")
            print("\nTotal Transactions:", len(transactions))

        print("======================================")

    elif number == 4:

        print("\n========== EXPENSE SUMMARY ==========")

        if len(transactions) == 0:
            print("No transactions yet!")
            continue

        total_income = 0
        total_expense = 0
        category_totals = {}

        for item in transactions:
            if item["type"] == "income":
                total_income += item["amount"]
            elif item["type"] == "expense":
                total_expense += item["amount"]

                cat = item["category"]
                if cat in category_totals:
                    category_totals[cat] += item["amount"]
                else:
                    category_totals[cat] = item["amount"]

        balance = total_income - total_expense

        print(f"Total Income     : Rs. {total_income:,.2f}")
        print(f"Total Expense    : Rs. {total_expense:,.2f}")
        print(f"Balance          : Rs. {balance:,.2f}")

        print("\nExpenses by Category:")
        if total_expense == 0:
            print("No expenses yet!")
        else:
            for cat, total in category_totals.items():
                percent = (total / total_expense) * 100
                print(f"{cat:12} : Rs. {total:,.2f} ({percent:.1f}%)")

        print("======================================")

    elif number == 5:

        print("\n========== MONTHLY REPORT ==========")

        try:
            year = int(input("Enter Year (e.g. 2026): "))
            month = int(input("Enter Month (1-12): "))
        except ValueError:
            print("Please enter numbers only!")
            continue

        if month < 1 or month > 12:
            print("Month must be between 1 and 12!")
            continue

        prefix = f"{year}-{month:02d}"

        month_income = 0
        month_expense = 0
        month_categories = {}
        count = 0

        for item in transactions:
            if item["date"].startswith(prefix):
                count += 1
                if item["type"] == "income":
                    month_income += item["amount"]
                else:
                    month_expense += item["amount"]
                    cat = item["category"]
                    if cat in month_categories:
                        month_categories[cat] += item["amount"]
                    else:
                        month_categories[cat] = item["amount"]

        print(f"\n========== {prefix} ==========")

        if count == 0:
            print("No transactions for this month!")
        else:
            print(f"Transactions     : {count}")
            print(f"Total Income     : Rs. {month_income:,.2f}")
            print(f"Total Expense    : Rs. {month_expense:,.2f}")
            print(f"Balance          : Rs. {month_income - month_expense:,.2f}")

            if month_expense > 0:
                print("\nExpenses by Category:")
                for cat, total in month_categories.items():
                    print(f"{cat:12} : Rs. {total:,.2f}")

        print("======================================")

    elif number == 6:

        print("\n========== DELETE TRANSACTION ==========")

        if len(transactions) == 0:
            print("No transactions to delete!")
            continue

        for index, item in enumerate(transactions, start=1):
            print(f"{index}. [{item['date']}] {item['type'].upper():8} | {item['category']:12} | Rs. {item['amount']:,.2f} | {item['description']}")

        try:
            delete_id = int(input("\nEnter Transaction ID: "))
        except ValueError:
            print("Please enter a number!")
            continue

        if delete_id < 1 or delete_id > len(transactions):
            print("Transaction not found!")
            continue

        found = transactions[delete_id - 1]

        print("\nTransaction Found!")
        print("ID          :", delete_id)
        print("Type        :", found["type"])
        print("Category    :", found["category"])
        print("Amount      :", found["amount"])
        print("Description :", found["description"])
        print("Date        :", found["date"])

        print("\nAre you sure you want to delete?")
        delete_choice = {1: "Yes", 2: "No"}
        for key, value in delete_choice.items():
            print(f"{key}. {value}")

        try:
            choice = int(input("Enter Choice: "))
        except ValueError:
            print("Please enter a number!")
            continue

        if choice == 1:
            transactions.pop(delete_id - 1)
            print("Transaction deleted successfully!")
        else:
            print("Delete cancelled.")

    elif number == 7:
        print("""\n========== EXIT ==========

        Thank you for using
        PERSONAL EXPENSE TRACKER!

        Have a great day!

==========================""")
        break

    else:
        print("Please Enter Correct Number!")