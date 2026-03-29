from tracker import ExpenseTracker

def menu ():
    tracker = ExpenseTracker()
    tracker.load_from_file()
    while True:
        print("\n===== Expense Tracker =====")
        print("\n1. Add Expense")
        print("2. View Total")
        print("3. Filter by Category")
        print("4. Show all Expenses")
        print("5. Category Summary")
        print("6. Exit")

        try:
            choice = int(input("Enter your Choice:"))
        except ValueError:
            print("Please enter a valid number: ")
            continue

        if choice == 1:
            try: 
                amount = float(input("Enter the amount:"))
            except ValueError:
                print("Invalid Amount")
                continue
            category = input("Enter the category:")
            tracker.add_expense(amount, category)
            tracker.save_to_file()

        elif choice == 2:
            print("Total: ₹", tracker.total_expense())

        elif choice == 3:
            category = input("Enter Category: ")
            expenses = tracker.filter_by_category(category)
            if not expenses:
                print("No expenses found for this category.")
            for exp in expenses:
                print(f"{exp['date']} | {exp['category']} | ₹{exp['amount']:.2f}")

        elif choice == 4:
            tracker.show_all()
        
        elif choice == 5:
            tracker.category_summary()

        elif choice == 6:
            confirm = input("Are you sure? (y/n): ")
            if confirm.lower() == 'y':
                print("Exiting...")
                break

        else:
            print("Invalid Choice")

if __name__ == "__main__":
    menu()