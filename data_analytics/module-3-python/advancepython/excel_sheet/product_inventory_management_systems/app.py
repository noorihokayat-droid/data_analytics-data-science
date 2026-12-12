# to import excel data
import pandas as pd
df = pd.read_excel(r"E:\tops\data_analytics\module-3-python\advancepython\excel_sheet\product_inventory_management_systems\Book1.xlsx", engine='openpyxl')



# import data using file handling

with open(r"E:\tops\data_analytics\module-3-python\advancepython\excel_sheet\product_inventory_management_systems\Book1.xlsx", 'rb') as f:
    data = f.read()
    if data:
        print("data imported successfully")
    else:
        print("data import failed")

#case based 
while True:
    print("press 1 : total products")
    print("press 2: total quantity sales")
    print("press 3: total sum of price")
    print("press 4: total sum of revenue")
    print("press 5: total profit gained")
    print("press 6: exit")

    choice = int(input("enter your choice: "))

    if choice == 1:
        print("TOTAL PRODUCTS :", len(df))

    elif choice == 2:
        print("TOTAL SALE QUANTITY PRODUCT :", df["QTY"].sum())

    elif choice == 3:
         print("SUM OF PRICE :", df["PRICE"].sum())

    elif choice == 4:
        print("SUM OF REVENUE :", df["REVENUE"].sum())

    elif choice == 5:
        profit = df["REVENUE"].sum() - df["PRICE"].sum()
        print("TOTAL PROFIT :", profit)

    elif choice == 6:
        print("Exiting...")
        break

    else:
        print("Invalid Choice")