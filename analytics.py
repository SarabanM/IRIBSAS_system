from data import sales

def sales_analytics():
    if not sales:
        print("No sales found")
        return
    revenue =0
    units =0
    items={}

    for row in sales:
        i = row.split(",")
        name =i[4]
        qty =int(i[5])
        amount =float(i[7])

        revenue += amount
        units  += qty

        items[name]=items.get(name,0)+amount

        best_item =max(items,key=items.get)
        print("\n === Sales Analytics ===","\n Total sale :",
              len(sales),"\n Total Units sold:",units,
              "\n Total Revenue :",revenue,
              "\nTop Selling Item :",best_item)
