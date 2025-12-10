from backend import db_helper


def test_fetch_expenses_for_data():
    expenses = db_helper.fetch_expenses_for_date("2024-08-15")

    assert len(expenses) == 1
    assert expenses[0]['amount'] == 10.0
    assert expenses[0]['category'] =="Shopping"
    assert expenses[0]["notes"] == "Bought potatoes"

def test_fetch_expenses_for_date_invalid_date():
    expenses = db_helper.fetch_expences_for_date("9999-08-15")

    assert len(expenses) == 0

def test_fetch_expense_summary_invalid_range():
    summary = db_helper.fetch_expence_summary("2099-01-01", "2099-12-3")

    assert len(summary) == 0

