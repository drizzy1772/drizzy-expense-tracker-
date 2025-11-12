







import argparse
import json
import os
from datetime import datetime

def load_data():
    if os.path.exists(suiii):
        f = open(suiii, encoding="utf-8")
        data = json.load(f)
        f.close()
        return data
    else:
        return []

def save_data(data):
    f = open(suiii, "w", encoding="utf-8")
    json.dump(data, f, indent=4)
    f.close()


def add_expense(description, amount, category=None):
    data = load_data()
    
    
    new_id = 1
    if len(data) > 0:
        ids = []
        for exp in data:
            ids.append(exp["id"]) #генератор айдишки
        new_id = max(ids) + 1
    
    expense = {
        "id": new_id,
        "date": datetime.now().strftime("%Y-%m-%d"),
        "description": description,
        "amount": amount,
    }
    
    if category:
        expense["category"] = category
    else:
        expense["category"] = "Uncategorized"
    
    data.append(expense)
    save_data(data)
    print("Expense added! ID:", expense['id'])


def list_expenses():
    data = load_data()
    if len(data) == 0:
        print("No expenses yet")
        return
    
    
    print("ID   Date         Description          Amount     Category") #списочек действий
    print("$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$")
    
    for exp in data:
        id_str = str(exp['id'])
        date_str = exp['date']
        desc = exp['description']
        amt = "$" + str(exp['amount'])
        cat = exp['category']
        
        print(f"{id_str:<5}{date_str:<13}{desc:<21}{amt:<11}{cat}")


def delete_expense(expense_id):
    data = load_data()
    found = False
    new_data = []
    
    for exp in data:
        if exp["id"] == expense_id:
            found = True
        else:
            new_data.append(exp)
    
    if not found:
        print("Error: expense was not founded")
        return
    
    save_data(new_data)
    print("Deleted!")


def update_expense(expense_id, description=None, amount=None, category=None):
    data = load_data()
    found = False
    
    for i in range(len(data)):
        if data[i]["id"] == expense_id:
            found = True
            
            if description:
                data[i]["description"] = description
            if amount:
                data[i]["amount"] = amount
            if category:
                data[i]["category"] = category
            
            break
    
    if found:
        save_data(data)
        print("Updated successfully")
    else:
        print("Error: not found")


def summary(month=None):
    data = load_data()
    
    if len(data) == 0:
        print("No data")
        return
    
    if month:
        
        filtered = []
        for exp in data:
            exp_date = datetime.strptime(exp["date"], "%Y-%m-%d")
            if exp_date.month == month: #фильтер по месяццам года
               filtered.append(exp)
        
        total = 0
        for exp in filtered:
            total += exp['amount']
        
        print(f"Total for month {month}: ${total}")
    else:
        
        total = 0
        for exp in data:
            total += exp['amount']
        print(f"Total: ${total}")
#общая сумма

def export_csv(filename="expenses.csv"):
    import csv
    
    data = load_data()
    if len(data) == 0:
        print("nothing to export")
        return
    
    f = open(filename, "w", newline="", encoding="utf-8")
    writer = csv.DictWriter(f, fieldnames=["id", "date", "description", "amount", "category"])
    writer.writeheader()
    
    for row in data:
        writer.writerow(row)
    
    f.close()
    print(f"Exported to {filename}")



def main():
    parser = argparse.ArgumentParser(description="Expense Tracker")
    subparsers = parser.add_subparsers(dest="command") #мейн база
    
    
    add_parser = subparsers.add_parser("add")
    add_parser.add_argument("--description", required=True)
    add_parser.add_argument("--amount", type=float, required=True)
    add_parser.add_argument("--category")
    
    
    list_parser = subparsers.add_parser("list")
    
    #must change under
    
    delete_parser = subparsers.add_parser("delete")
    delete_parser.add_argument("--id", type=int, required=True)
    
    update_parser = subparsers.add_parser("update")
    update_parser.add_argument("--id", type=int, required=True)

    update_parser.add_argument("--description")

    update_parser.add_argument("--amount", type=float)
    update_parser.add_argument("--category")
    
    
    summary_parser = subparsers.add_parser("summary")
    summary_parser.add_argument("--month", type=int)
    
    
    export_parser = subparsers.add_parser("export")
    export_parser.add_argument("--filename", default="expenses.csv")
    
    args = parser.parse_args()
    
    
    if args.command == "add":
        add_expense(args.description, args.amount, args.category)
    elif args.command == "list":
        list_expenses()
    elif args.command == "delete":
        delete_expense(args.id)
    elif args.command == "update":
        update_expense(args.id, args.description, args.amount, args.category)
    elif args.command == "summary":
        summary(args.month)
    elif args.command == "export":
        export_csv(args.filename)
    else:
        parser.print_help()

suiii = "expenses.json"

if __name__ == "__main__":
    main()