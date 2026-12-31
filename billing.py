from datetime import datetime
from data import sales
from Stocklist import inventory,view_inventory


def create_bill():
    customer= input("Customer Nmae: ").strip() or " walkin"

    cart=[]
    total =0.0

    while True:
        view_inventory()
        item_id =input("Enter item ID (or 'done' to compelete): ").strip()
        if item_id.lower()== "done":
            break
        if item_id not in inventory:
            print("**Invalid Item ID**")
            continue
        qty = int(input("Please The quantity :"))

        if qty<=0:
            print("Quantity must be above 0.")
            continue
        if qty>inventory[item_id]["stock"]:
            print("Insufficinet stock available :",inventory[item_id]["stock"])
            continue
        item =inventory[item_id]
        line_total =item["price"]*qty
        item["stock"] -=qty
        total += line_total

        cart.append((item_id,item["name"],qty,item["price"],line_total))

        if not cart :
            print ("no Item purchase")
            return
        timestamp= datetime.now().strftime("%d/%m/%Y, %H:%M:%S")
        print("\n === Customer BIll ===")
        print("Customer :",customer)
        print("Date :",timestamp)
        print("Item Name :",item["name"])
        print("Quantity :",qty)
        print("Total amount :",line_total)
        print("\n ***Thank You for shopping with us***")

        for item_id,name,qty,price,line_total in cart:
            record =(f"{timestamp},{customer},{item_id},"
                     f"{name},{qty},{price :.2f},{line_total :.2f}")
            sales.append(record)

            print("sale recored")
def view_bills():
    if not sales:
        print("Not Bill Recored")
        return
    print("\n === Customer Bills ===")
    for bill in sales:
        print(bill)