from datetime import datetime
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd


def export_to_excel(transactions):
    """Export saved transactions and a summary sheet to an Excel workbook."""
    if not transactions:
        print("There are no transactions to export.")
        return

    dataframe = pd.DataFrame(transactions)
    dataframe["amount"] = pd.to_numeric(dataframe["amount"], errors="coerce")
    dataframe["date"] = pd.to_datetime(dataframe["date"], errors="coerce")

    income = dataframe.loc[dataframe["type"] == "Income", "amount"].sum()
    expenses = dataframe.loc[dataframe["type"] == "Expense", "amount"].sum()

    summary = pd.DataFrame({
        "Metric": ["Total Income", "Total Expenses", "Remaining Balance"],
        "Amount (Rs.)": [income, expenses, income - expenses]
    })

    filename = f"expense_report_{datetime.now():%Y%m%d_%H%M%S}.xlsx"
    try:
        with pd.ExcelWriter(filename, engine="openpyxl") as writer:
            dataframe.to_excel(writer, sheet_name="Transactions", index=False)
            summary.to_excel(writer, sheet_name="Summary", index=False)
        print(f"Excel report created: {Path(filename).resolve()}")
    except ImportError:
        print("Excel export needs openpyxl. Install it using: pip install openpyxl")
    except Exception as error:
        print(f"Could not create Excel report: {error}")


def generate_expense_chart(transactions):
    """Create a pie chart showing expenses grouped by category."""
    expense_rows = [row for row in transactions if row["type"] == "Expense"]
    if not expense_rows:
        print("No expense records are available to chart.")
        return

    dataframe = pd.DataFrame(expense_rows)
    dataframe["amount"] = pd.to_numeric(dataframe["amount"], errors="coerce")
    totals = dataframe.groupby("category")["amount"].sum().sort_values(ascending=False)

    if totals.empty or totals.sum() <= 0:
        print("There is no valid expense data to chart.")
        return

    filename = f"expense_chart_{datetime.now():%Y%m%d_%H%M%S}.png"
    plt.figure(figsize=(8, 6))
    plt.pie(totals, labels=totals.index, autopct="%1.1f%%", startangle=90)
    plt.title("Expenses by Category")
    plt.tight_layout()
    plt.savefig(filename)
    plt.close()
    print(f"Expense chart saved as: {Path(filename).resolve()}")
