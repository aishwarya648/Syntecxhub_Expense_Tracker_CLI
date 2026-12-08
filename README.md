# Expense Tracker CLI

A command-line Python application to record income and expenses, store transactions in CSV, calculate balances, create monthly summaries, export Excel reports, and generate expense charts.

## Features

- Add income and expense transactions.
- Save records permanently in `transactions.csv`.
- View all transactions.
- Calculate total income, total expenses, and remaining balance.
- Generate a monthly summary and category-wise expense totals.
- Search transactions by date, type, category, or description.
- Export transactions and a summary sheet to Excel.
- Generate a pie chart of expenses by category.
- Validate amounts and dates.

## Technologies

- Python 3
- CSV module
- `datetime` and `os` standard-library modules
- Pandas
- Matplotlib
- OpenPyXL

## Project Structure

```text
Expense_Tracker_CLI/
├── main.py
├── reports.py
├── transactions.csv
├── requirements.txt
└── README.md
```

`transactions.csv` is created automatically the first time the program runs.

## Setup and Run

1. Install Python 3.
2. Open a terminal in this project folder.
3. (Optional) Create and activate a virtual environment:

   Windows:
   ```powershell
   python -m venv venv
   .\venv\Scripts\activate
   ```

   macOS/Linux:
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```

4. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

5. Run the application:

   ```bash
   python main.py
   ```

## Menu

1. Add Income
2. Add Expense
3. View All Transactions
4. View Monthly Summary
5. Check Overall Balance
6. Search Transactions
7. Export Transactions to Excel
8. Generate Expense Chart
9. Exit

## CSV Data Format

The application stores records with these columns:

- `id`: unique transaction number
- `date`: transaction date in `YYYY-MM-DD` format
- `type`: `Income` or `Expense`
- `category`: transaction category
- `amount`: positive amount
- `description`: optional notes

## Example

If the user records income of Rs. 10,000 and expenses of Rs. 2,000 and Rs. 1,500, the overall balance is:

`10,000 - (2,000 + 1,500) = Rs. 6,500`

## Output Files

- `transactions.csv` — saved transaction data
- `expense_report_*.xlsx` — Excel workbook with Transactions and Summary sheets
- `expense_chart_*.png` — expense distribution pie chart

## Notes

- Enter dates in `YYYY-MM-DD` format.
- Enter the month for monthly summaries in `YYYY-MM` format.
- The balance is a simple total of all recorded income minus all recorded expenses; it is not connected to a bank account.
