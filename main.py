from tracker import FinanceTracker
from data import transactions
from utils import print_menu

def main():
    tracker = FinanceTracker(transactions)

    while True:
        print_menu()
        choice = input("Choose option: ")

        if choice == "1":
            tracker.add_transaction()
        elif choice == "2":
            tracker.view_transactions()
        elif choice == "3":
            tracker.show_balance()
        elif choice == "4":
            tracker.analyze_spending()
        elif choice == "5":
            print("👋 Goodbye!")
            break
        else:
            print("❌ Invalid choice!")

if __name__ == "__main__":
    main()