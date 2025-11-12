Drizzy Expense Tracker

-----------------------------------------


📘 Description

A simple command-line expense tracker built with Python.
It lets you add, list, update, and delete expenses — all stored in a local JSON file.
No database needed.

➕ Add new expenses

📋 View all expenses in a table

✏️ Edit or delete by ID

📁 Auto-save to JSON

📆 Date added automatically

---------------------------------------

🧩 Tech Stack

Language: Python 3

Modules: json, os, datetime, argparse
---------------------------------------

🚀 How to Run

Save your file as main.py (or any name you like).

Open the terminal in the same folder.

-------------------------------------

Run:

python main.py


Then call functions inside the code, for example:

add_expense("Coffee", 3.5, "Food")
list_expenses()
update_expense(1, amount=4.0)
delete_expense(1)


--------------------------------------

🧠 Notes

Data is saved automatically to a JSON file.

Each expense gets a unique ID.

Works completely offline.
