import json
import os
import csv
from datetime import datetime
from finance_tracker.expense import Expense

DATA_FILE = "data/expenses.json"
BACKUP_FOLDER = "data/backup/"
EXPORT_FOLDER = "data/exports/"


def save_expenses(expenses):

    data = [e.to_dict() for e in expenses]

    with open(DATA_FILE, "w") as f:
        json.dump(data, f, indent=4)


def load_expenses():

    expenses = []

    if not os.path.exists(DATA_FILE):
        return expenses

    with open(DATA_FILE, "r") as f:
        data = json.load(f)

        for item in data:
            expenses.append(Expense.from_dict(item))

    return expenses


def backup_data():

    if not os.path.exists(BACKUP_FOLDER):
        os.makedirs(BACKUP_FOLDER)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

    backup_file = BACKUP_FOLDER + f"backup_{timestamp}.json"

    with open(DATA_FILE, "r") as original:
        data = json.load(original)

    with open(backup_file, "w") as backup:
        json.dump(data, backup, indent=4)


def export_csv(expenses):

    if not os.path.exists(EXPORT_FOLDER):
        os.makedirs(EXPORT_FOLDER)

    filename = EXPORT_FOLDER + "expenses.csv"

    with open(filename, "w", newline="") as f:

        writer = csv.writer(f)

        writer.writerow(["Date", "Amount", "Category", "Description"])

        for e in expenses:
            writer.writerow([e.date, e.amount, e.category, e.description])