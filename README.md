# Python Expense Tracker

A clean, **terminal-based budget & expense tracking tool** in Python.  
Track your monthly spending, stay within budget, and see your expenses broken down by category — all right from your command line.

*Inspired by the [YouTube Python Project Series](https://www.youtube.com/watch?v=HTD86h69PtE), extended with menus, file storage, and color-coded budget warnings.*

---

## Features

**Set a Monthly Budget** — Saved locally for future runs.  
**Add Expenses** — With name, amount, and category.  
**Categorize Spending** — Choose from:
- `Food`
- `Home`
- `Car`
- `Personal`
- `Education/Work`
- `Debt/Savings`
- `Misc`

**View a Monthly Summary**:
- **Expenses by Category**
- **Total Spent**
- **Remaining Budget**
- **Daily Spend Recommendation**

**Color Indicators**:
- **Green** — You're on track
- **Red** — Overspent

---

## Project Structure

- `expense.py` — Defines the Expense class
- `main.py` — Main application code
- `budget.txt` — Stores monthly budget (auto-created)
- `expense.csv` — Stores all expense entries (auto-created)
- `README.md` — This file

---

## Notes & Tips
- Data is saved locally in budget.txt and expense.csv.
- Deleting these files will reset your budget and expenses.
- If no budget is set, summaries will not work until you choose Set Budget.
