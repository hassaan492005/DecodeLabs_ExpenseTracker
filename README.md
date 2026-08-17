# 💰 Expense Tracker

A professional **console-based Expense Tracker built with Python** that allows users to record, manage, search, analyze, and delete their daily expenses.

This project was developed as **Project 2 – Expense Tracker** for the Python Programming Industrial Training Kit. The main objective of the project is to understand **mathematical operations, accumulators, continuous data entry, and basic data processing using Python**.

---

## 📌 Project Overview

Managing daily expenses is an important part of personal financial management. This Expense Tracker provides a simple command-line interface where users can enter their expenses and keep track of their total spending.

The application uses Python programming concepts to continuously collect expense data, calculate the running total, organize expenses into categories, and provide useful spending statistics.

The core calculation follows the accumulator concept:

```python
total_spent = total_spent + amount
```

Every time a new expense is added, its amount is added to the current total.

---

## 🎯 Project Objectives

The main objectives of this project are:

* Understand Python variables and data types.
* Practice mathematical operations.
* Understand and implement accumulator logic.
* Accept continuous user input.
* Store multiple expenses.
* Organize expenses by category.
* Calculate total spending.
* Calculate average spending.
* Find the highest and lowest expenses.
* Search recorded expenses.
* Delete individual expenses.
* Clear all stored expenses.
* Practice functions and loops.
* Implement input validation.
* Build a complete menu-driven Python application.

---

## ✨ Features

### 1. ➕ Add Expense

Users can add a new expense by entering:

* Expense amount
* Expense description
* Expense category

The application automatically records the current date.

Example:

```text
Amount      : 500
Description : Grocery Shopping
Category    : Shopping
Date        : 2026-08-17
```

The running total is updated automatically.

---

### 2. 📋 View All Expenses

Users can view all recorded expenses in a structured table.

The table displays:

* Expense number
* Date
* Category
* Description
* Amount

Example:

```text
No.  Date           Category          Description             Amount
--------------------------------------------------------------------
1    2026-08-17     Food              Lunch                   500.00
2    2026-08-17     Transport         Bus Ticket              200.00
3    2026-08-17     Shopping          Clothes                1500.00
--------------------------------------------------------------------
                                                     TOTAL: 2200.00
```

---

### 3. 📊 Expense Summary

The application provides useful statistics about recorded expenses.

It calculates:

* Number of expenses
* Total amount spent
* Highest expense
* Lowest expense
* Average expense

Example:

```text
Number of Expenses : 3
Total Spent        : 2200.00
Highest Expense    : 1500.00
Lowest Expense     : 200.00
Average Expense    : 733.33
```

---

### 4. 📂 Category Summary

Expenses can be organized into different categories:

* Food
* Transport
* Shopping
* Bills
* Education
* Entertainment
* Other

The application calculates the amount spent in each category and displays its percentage of total spending.

Example:

```text
Food                    500.00   (22.7%)
Transport               200.00   (9.1%)
Shopping               1500.00   (68.2%)
```

---

### 5. 🔎 Search Expenses

Users can search for expenses using:

* Expense description
* Expense category

For example, searching for:

```text
Food
```

will display expenses belonging to the Food category.

---

### 6. 🗑️ Delete Expense

Users can select an expense from the list and delete it.

When an expense is deleted:

1. The expense is removed.
2. Its amount is subtracted from the total.
3. The updated total is displayed.

---

### 7. 🧹 Clear All Expenses

The application provides an option to remove all recorded expenses.

Before deleting everything, the application asks the user for confirmation:

```text
Are you sure you want to delete ALL expenses? (yes/no):
```

This helps prevent accidental deletion.

---

### 8. 🛡️ Input Validation

The program validates user input to prevent common errors.

For example:

```text
Enter expense amount: abc
Invalid amount. Please enter a number.
```

It also prevents users from entering zero or negative expense amounts.

---

### 9. 📅 Automatic Date Recording

Whenever an expense is added, the application automatically records the current date using Python's `datetime` module.

Example:

```text
2026-08-17
```

---

### 10. 🚪 Exit Option

Users can safely exit the application through the main menu.

Before exiting, the program displays the final amount spent.

---

## 🖥️ Application Menu

When the application starts, users see:

```text
============================================================
                 EXPENSE TRACKER
============================================================
1. Add Expense
2. View All Expenses
3. Expense Summary
4. Category Summary
5. Search Expense
6. Delete Expense
7. Clear All Expenses
8. Exit
============================================================
Enter your choice (1-8):
```

---

## 🛠️ Technologies Used

| Technology             | Purpose                            |
| ---------------------- | ---------------------------------- |
| Python                 | Main programming language          |
| Python Lists           | Store multiple expenses            |
| Python Dictionaries    | Store expense information          |
| Functions              | Organize application logic         |
| Loops                  | Handle continuous user interaction |
| Conditional Statements | Control program decisions          |
| `datetime`             | Record expense dates               |
| Exception Handling     | Validate user input                |

---

## 🧠 Python Concepts Used

This project demonstrates several important Python programming concepts.

### Variables

Variables are used to store values such as expense amounts and totals.

```python
total_spent = 0.0
```

### Accumulator

The most important concept required by the project is the accumulator:

```python
total_spent = total_spent + amount
```

This continuously adds new expenses to the total.

### Lists

A list stores all expense records:

```python
expenses = []
```

### Dictionaries

Each expense is stored using a dictionary:

```python
expense = {
    "amount": amount,
    "description": description,
    "category": category,
    "date": date
}
```

### Functions

The application is divided into separate functions such as:

```python
add_expense()
view_expenses()
expense_summary()
category_summary()
search_expense()
delete_expense()
clear_expenses()
```

### Loops

A `while` loop keeps the main application running until the user chooses Exit.

### Exception Handling

`try` and `except` are used to handle invalid numerical input.

---

## 📁 Project Structure

```text
CodeAlpha_ExpenseTracker/
│
├── expense_tracker.py
└── README.md
```

### `expense_tracker.py`

Contains the complete Python source code for the Expense Tracker application.

### `README.md`

Contains project documentation, features, setup instructions, and usage information.

---

## ⚙️ Installation

### Step 1: Install Python

Make sure Python is installed on your computer.

Check the installed version:

```bash
python --version
```

or:

```bash
py --version
```

---

### Step 2: Clone the Repository

Clone the project from GitHub:

```bash
git clone https://github.com/YOUR_USERNAME/CodeAlpha_ExpenseTracker.git
```

Replace `YOUR_USERNAME` with your GitHub username.

---

### Step 3: Open the Project Folder

```bash
cd CodeAlpha_ExpenseTracker
```

---

### Step 4: Run the Application

Run:

```bash
python expense_tracker.py
```

If `python` does not work, try:

```bash
py expense_tracker.py
```

---

## ▶️ How to Use

### Step 1 — Start the application

```bash
python expense_tracker.py
```

### Step 2 — Select an option

For example:

```text
Enter your choice (1-8): 1
```

### Step 3 — Enter the expense

```text
Enter expense amount: 500
Enter expense description: Grocery
Choose category (1-7): 1
```

### Step 4 — View the updated total

```text
Expense added successfully!

Amount      : 500.00
Description : Grocery
Category    : Food
Date        : 2026-08-17
Total Spent : 500.00
```

### Step 5 — Continue adding expenses

The application allows users to add as many expenses as needed during the current session.

---

## 🧪 Example

Suppose the user enters:

```text
100  → Lunch
200  → Transport
500  → Shopping
```

The program calculates:

```text
100 + 200 + 500 = 800
```

The final result becomes:

```text
Total Spent: 800.00
```

This demonstrates the project's main accumulator requirement.

---

## 📊 Example Workflow

```text
START
  │
  ▼
Display Main Menu
  │
  ├── Add Expense
  │       │
  │       ▼
  │   Enter Amount
  │       │
  │       ▼
  │   Enter Description
  │       │
  │       ▼
  │   Select Category
  │       │
  │       ▼
  │   Store Expense
  │       │
  │       ▼
  │   Update Total
  │
  ├── View Expenses
  │
  ├── Expense Summary
  │
  ├── Category Summary
  │
  ├── Search Expense
  │
  ├── Delete Expense
  │
  ├── Clear Expenses
  │
  └── Exit
          │
          ▼
         END
```

---

## 🔢 Core Calculation

The project is based on the accumulator concept.

Initial value:

```python
total_spent = 0.0
```

When the first expense is added:

```python
total_spent = total_spent + amount
```

If the expense is `100`:

```text
0 + 100 = 100
```

After another expense of `50`:

```text
100 + 50 = 150
```

After another expense of `20`:

```text
150 + 20 = 170
```

Therefore:

```text
Total Spent = 170
```

---

## ⚠️ Current Limitations

This version is a **console-based application** and stores expense information in memory.

Therefore:

* Data is not permanently stored in a database.
* Expenses are lost when the program is closed.
* There is no graphical user interface.
* There is no user login system.
* There is no cloud synchronization.

These limitations are intentional for this Python programming project, whose documented goal is to practice continuous data entry, mathematical processing, and accumulator logic.

---

## 🚀 Future Improvements

The project can be expanded in the future with:

* SQLite database integration
* CSV/Excel export
* Graphical User Interface using Tkinter
* Web interface using Flask
* Monthly expense reports
* Budget management
* Income tracking
* Expense charts and graphs
* User authentication
* Persistent data storage
* PDF report generation
* Cloud database integration

---

## 🎓 Learning Outcomes

By completing this project, the following programming skills are practiced:

* Python programming fundamentals
* Variables and data types
* Arithmetic operations
* Accumulator logic
* Lists and dictionaries
* Functions
* Loops
* Conditional statements
* Exception handling
* User input processing
* Data organization
* Basic data analysis
* Menu-driven application development

The project is designed as a hands-on Python milestone, emphasizing practical programming rather than theory alone.

---

## 📜 Project Information

**Project:** Expense Tracker
**Project Number:** Project 2
**Training Track:** Python Programming
**Batch:** 2026
**Training Organization:** DecodeLabs

The supplied project document identifies this as Project 2 in the Python Programming track and describes the Expense Tracker as the processing milestone.

---

## 👨‍💻 Author

**Muhammad Hassaan Hussain**

Computer Science Student
Python & Machine Learning Enthusiast

---

## ⭐ Acknowledgment

This project was developed as part of the Python Programming Industrial Training Project 2.

The project focuses on applying Python programming concepts through hands-on development and practical problem solving.

---

## 📄 License

This project is created for educational and training purposes.

You are free to study, modify, and improve the code for learning purposes.

---

## ⭐ If You Like This Project

If you find this project useful, consider giving the repository a ⭐ on GitHub.

Thank you for checking out the **Expense Tracker**! 🚀
