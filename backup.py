import gzip
from data import sales

def backup_sales():
    if not sales:
        print("No sales Rocorded")
        return
    filename = "Sales_backup.txt.gz"

    content = "\n".join(sales)+"\n"
    with gzip.open(filename,"wt",encoding="utf-8")as f:f.write(content)
    print("Backup Compeleted :",filename)