
import json
from datetime import datetime

StorageJson = "Storage.json"

try:
    with open(StorageJson, "r") as f:
        Storage = json.load(f)

except FileNotFoundError:
    Storage = []

def add(args):
    if len(args) == 3:
        max_id = max((i["ID"] for i in Storage), default=0) + 1
        date = datetime.today().strftime("%Y-%m-%d")

        Storage.append({
            "ID": max_id,
            "Date": date,
            "Description": args[1],
            "value": float(args[2])
        })
    else:
        print("Please enter a valid command")

def delete(args):
    for i in Storage:
        if i["ID"] == int(args[1]):
            Storage.remove(i)
            return True
    return False
def view():
    for i in Storage:
        print(i)
def update(storage, ent):
    for i in storage:
        if i["ID"] == int(ent[1]):
            i["Description"] = ent[2]
            i["value"] = float(ent[3])
            return True

    return False

def view_sum(storage):
    return sum(float(i["value"]) for i in storage)

def view_by_month(month):
    try:
        month = int(month)
    except:
        print("Invalid month")
        return

    filtered = [
        i for i in Storage
        if datetime.fromisoformat(i["Date"]).month == month
    ]
    return view_sum(filtered)

def save():
    with open(StorageJson, "w") as f:
        json.dump(Storage, f, indent=4)


while True:

    entry = str(input("insert your command:")).split(" ")

    match entry[0]:
        case "add":
            add(entry)
            save()
        case "delete":
            delete(entry)
            save()
        case "view":
            view()
        case "update":
            print(update(Storage,entry))
            save()
        case "view-by-month":
            print(f"Total Expenses: ${view_by_month(int(entry[1]))}")
            save()
        case "view-sum":
            print(f"Total Expenses: ${view_sum(Storage)}")
            save()
        case "exit":
            break
        case _:
            print("error")


with open(StorageJson, "w") as f:
    json.dump(Storage, f, indent=4)