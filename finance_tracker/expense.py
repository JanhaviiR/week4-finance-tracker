from datetime import datetime

class Expense:

    def __init__(self, date, amount, category, description):

        self.date = self.validate_date(date)
        self.amount = self.validate_amount(amount)
        self.category = category
        self.description = description


    def validate_date(self, date):

        try:
            datetime.strptime(date, "%Y-%m-%d")
            return date
        except ValueError:
            raise ValueError("Date must be YYYY-MM-DD")


    def validate_amount(self, amount):

        amount = float(amount)

        if amount <= 0:
            raise ValueError("Amount must be positive")

        return amount


    def to_dict(self):

        return {
            "date": self.date,
            "amount": self.amount,
            "category": self.category,
            "description": self.description
        }


    @staticmethod
    def from_dict(data):

        return Expense(
            data["date"],
            data["amount"],
            data["category"],
            data["description"]
        )