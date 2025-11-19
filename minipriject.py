expenses = []

def add_expense():
    amount = input("Enter expense amount: ")
    category = input("Enter expense category: ")
    expenses.append((amount, category))
    print("Expense added.")

def show_expenses():
    if not expenses:
        print("No expenses recorded yet.")
    else:
        print("List of Expenses:")
        for i, (amount, category) in enumerate(expenses, 1):
            print(f"{i}. Amount: {amount}, Category: {category}")

while True:
    print("\nMenu:")
    print("1. Add Expense")
    print("2. Show Expenses")
    print("3. Exit")
    choice = input("Select option: ")
    
    if choice == '1':
        add_expense()
    elif choice == '2':
        show_expenses()
    elif choice == '3':
        print("Exiting. Goodbye!")
        break
    else:
        print("Invalid input. Please select 1, 2, or 3.")
