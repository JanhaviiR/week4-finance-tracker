from finance_tracker.expense import Expense

def test_expense():

    e = Expense("2025-01-01", 500, "Food", "Lunch")

    assert e.amount == 500