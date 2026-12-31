from Stocklist import add_item ,view_inventory   
from billing import create_bill,view_bills
from backup import backup_sales
from analytics import sales_analytics
import time
from Login import login
def welcome_screen():
    print("\n APPLICATION STARTED ")
    print ("\n Loading-please-wait",end="")
    for i in range(7):
        time.sleep(2)
        print ("!",end="",flush=True) 


def main():
  if login():
    welcome_screen()
    while True:
        print("\n === === === === === ===")
        print("\n Welcome to IRIBSAS system")
        print("\n === === === === === ===")
        print("\n1.Add Items")
        print("2.Update Stock")
        print("3.View Inventory")
        print("4.Create Bill & Record Sale")
        print("5.Sale analytics")
        print("6.Backup Sale")
        print("7.view Bills")
        print("8.Exit")


        choice = input("Choose an option below")
        if choice =="1":
            print("\n Add Item Selected")
            add_item()
        elif choice =="2":
            print("\n Update stock Selected")
        elif choice =="3":
            print("\n View Inventory Selected")
            view_inventory()
        elif choice =="4":
            print("\n Create Bill & Record Sale  Selected")
            create_bill()
        elif choice =="5":
            print("\nSale analytics selected")
            sales_analytics()
        elif choice == "6":
            print("\n Backup Sale Selected")
            backup_sales()
        elif choice == "7":
            print("\n View bills Selected")
            view_bills()
        elif choice =="8":
            print("Application Exited")
            print ("Thank You for using IRIBSAS")
            break
        else:
            print("Please Enter Valid Choice")
    else:
        print("Login Failed. Exiting the application.")

if __name__ == "__main__":
 main()