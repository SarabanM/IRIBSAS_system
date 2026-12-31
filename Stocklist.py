from data import inventory

def add_item():
 item_id = input("Please Enter The Item ID").strip()

 if item_id in inventory:
  print("Item Already Exitise")
  print("\n Please Enter Vdlid IT")
  return
 name = input("Enter The Item name:").strip()
 price =float (input("Please Enter The price:"))
 stock =int(input("Please enter The Stock Quantity:"))
 inventory[item_id]={
  "name":name,"price":price,"stock":stock
 }
 print ("\nItem Added sucessfully")

def Update_stock():
 item_id = input("Please Enter the Item_ID :")
 if item_id not in inventory:
  print("\n Item Not Found")
  return
 add_qty = int(input("Pleae enter the stock Quantity :"))
 new_stock = inventory["item_id"]["stock"]+add_qty
 if new_stock<0:
  print("stock cannot be negative")
  return
 inventory["item_id"]["stock"]=new_stock
 print("Stock updated :",new_stock)

def view_inventory():
 print("\n*****Inventory****")
 for item_id,details in inventory.items():
      status ="low Stock" if details["stock"] < 5 else"ok"
      print(f"ID:{item_id}|"
          f"name:{details['name']}|"
          f"price:{details['price']:.2f}|"
          f"stock:{details['stock']}|{status}")
