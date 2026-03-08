from collections import defaultdict


def monthly_report(expenses, month):

    report = []

    for e in expenses:

        if e.date[5:7] == month:
            report.append(e)

    return report


def category_breakdown(expenses):

    categories = defaultdict(float)

    for e in expenses:
        categories[e.category] += e.amount

    return categories


def print_report(expenses):

    total = sum(e.amount for e in expenses)

    print("\n----- Monthly Report -----")

    for e in expenses:
        print(e.date, e.category, e.amount, "-", e.description)

    print("\nTotal:", total)


def print_category_chart(categories):

    print("\nExpense Breakdown:")

    for category, amount in categories.items():

        bar = "#" * int(amount / 10)

        print(f"{category:15} | {bar} {amount}")