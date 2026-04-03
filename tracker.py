class FinanceTracker:
    def __init__(self, transactions):
        self.transactions = transactions

    def add_transaction(self):
        try:
            t_type = input("Type (income/expense): ").lower()
            amount = float(input("Amount: "))
            category = input("Category: ").lower()

            if t_type not in ["income", "expense"]:
                print("❌ Invalid type!")
                return

            self.transactions.append({
                "type": t_type,
                "amount": amount,
                "category": category
            })

            print("✅ Transaction added!")

        except:
            print("⚠️ Invalid input!")

    def view_transactions(self):
        if not self.transactions:
            print("No transactions yet.")
            return

        for t in self.transactions:
            print(f"{t['type']} | {t['amount']} | {t['category']}")

    def show_balance(self):
        income = sum([t["amount"] for t in self.transactions if t["type"] == "income"])
        expense = sum([t["amount"] for t in self.transactions if t["type"] == "expense"])

        print(f"💰 Balance: {income - expense}")

    def analyze_spending(self):
        expenses = [t for t in self.transactions if t["type"] == "expense"]

        if not expenses:
            print("No expenses to analyze.")
            return

        category_totals = {}

        for t in expenses:
            cat = t["category"]
            category_totals[cat] = category_totals.get(cat, 0) + t["amount"]

        max_category = max(category_totals, key=category_totals.get)

        print("📊 Spending by category:")
        for cat in category_totals:
            print(f"{cat}: {category_totals[cat]}")

        print(f"🔥 Highest spending: {max_category}")