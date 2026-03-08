from finance_tracker.expense import Expense
from finance_tracker.expense_manager import ExpenseManager
from finance_tracker.file_handler import save_expenses, load_expenses, backup_data, export_csv
from finance_tracker.reports import monthly_report, category_breakdown, print_report, print_category_chart
from finance_tracker.utils import get_input, get_float


def start_app():

    manager = ExpenseManager()

    manager.expenses = load_expenses()

    while True:

        print("\n===== Personal Finance Tracker =====")
        print("1. Add Expense")
        print("2. View All Expenses")
        print("3. Search by Category")
        print("4. Monthly Report")
        print("5. Export CSV")
        print("6. Backup Data")
        print("7. Exit")

        choice = input("Select option: ")

        if choice == "1":

            date = get_input("Date (YYYY-MM-DD): ")
            amount = get_float("Amount: ")
            category = get_input("Category: ")
            description = get_input("Description: ")

            expense = Expense(date, amount, category, description)

            manager.add_expense(expense)

            save_expenses(manager.expenses)

            print("Expense added")


        elif choice == "2":

            for e in manager.get_all_expenses():
                print(e.date, e.category, e.amount, "-", e.description)


        elif choice == "3":

            category = get_input("Category: ")

            results = manager.search_by_category(category)

            for e in results:
                print(e.date, e.amount, e.description)


        elif choice == "4":

            month = get_input("Month (MM): ")

            report = monthly_report(manager.expenses, month)

            print_report(report)

            categories = category_breakdown(report)

            print_category_chart(categories)


        elif choice == "5":

            export_csv(manager.expenses)

            print("Exported to CSV")


        elif choice == "6":

            backup_data()

            print("Backup created")


        elif choice == "7":

            print("Goodbye")

            break


        else:
            print("Invalid choice")