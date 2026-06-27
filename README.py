# 💰 Expense Tracker — StarInfoSec Internship Project

A simple, beginner-friendly **command-line Expense Tracker** built in Python.  
No external libraries needed — just pure Python 3!

---

## 📌 Features

| Feature | Description |
|---|---|
| ➕ Add Expense | Add title, category, and amount |
| 📋 View All | See all expenses in a table with total |
| 🗑️ Delete | Remove any expense by number |
| 🔍 Search | Filter expenses by category |
| 📅 Monthly Summary | See total spending for a specific month |
| 📊 Category Summary | See spending breakdown per category |

---

## 🛠️ Technologies Used

- **Python 3** — Programming language
- **JSON** — Data storage (no database needed)
- **os / datetime** — Built-in Python modules

---

## 📁 Project Structure

```
expense_tracker/
│
├── expense_tracker.py   ← Main program (all features here)
├── expenses.json        ← Auto-created when you add an expense
└── README.md            ← Project documentation
```

---

## ▶️ How to Run

### Step 1 — Make sure Python is installed
```bash
python --version
```
You need Python 3.6 or above.

### Step 2 — Download the project
```bash
git clone https://github.com/YOUR_USERNAME/expense-tracker.git
cd expense-tracker
```

### Step 3 — Run the program
```bash
python expense_tracker.py
```

No `pip install` needed. It works right away!

---

## 🖥️ Sample Output

```
==================================================
   StarInfoSec | Expense Tracker
==================================================

--- MAIN MENU ---
1. Add Expense
2. View All Expenses
3. Delete Expense
4. Search by Category
5. Monthly Summary
6. Category-wise Summary
7. Exit

Enter your choice (1-7):
```

```
--- ALL EXPENSES ---

No.   Title                Category     Amount      Date
-----------------------------------------------------------------
1     Lunch                Food          ₹150.00   2025-06-10 12:30
2     Bus Ticket           Travel         ₹40.00   2025-06-10 14:00
3     Electricity Bill     Bills        ₹800.00   2025-06-11 09:00
-----------------------------------------------------------------
TOTAL                                 ₹990.00
```

---

## 📊 How Data is Stored

Expenses are saved automatically in `expenses.json`:

```json
[
    {
        "id": 1718000000,
        "title": "Lunch",
        "category": "Food",
        "amount": 150.0,
        "date": "2025-06-10 12:30"
    }
]
```

---

## 🔄 Workflow Diagram

```
User starts program
        ↓
    Main Menu shown
        ↓
  User picks option
        ↓
Program runs feature → Reads/Writes expenses.json
        ↓
  Result shown to user
        ↓
  Back to Main Menu
```

---

## 👨‍💻 Developer

- **Name**: [Your Name]
- **Internship**: StarInfoSec Project Internship Program
- **Project**: Expense Tracker

---

## 📜 License

This project is built for educational purposes as part of the StarInfoSec internship.
