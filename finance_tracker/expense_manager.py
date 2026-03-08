class ExpenseManager:

    def __init__(self):
        self.expenses = []


    def add_expense(self, expense):
        self.expenses.append(expense)


    def remove_expense(self, index):

        if 0 <= index < len(self.expenses):
            del self.expenses[index]


    def get_all_expenses(self):
        return self.expenses


    def search_by_category(self, category):

        return [e for e in self.expenses if e.category.lower() == category.lower()]


    def search_by_month(self, month):

        return [e for e in self.expenses if e.date[5:7] == month]


    def total_expenses(self):

        return sum(e.amount for e in self.expenses)