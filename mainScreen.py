from tkinter import *
import SupplierEntry
import Supplierlist
import productEntry
import productlist
import purchaseEntry
import purchaselist
import customerEntry
import customerlist
import salesEntry
import saleslist



root = Tk()
#root.geometry("500x300")
#root.resizable(False, False)

def Supplier_Entry():
    SupplierEntry.Display_Supplier_Entry()

def Display_Supplier_list():
    Supplierlist.show_supplier_list()

def product_Entry():
    productEntry.Display_product_Entry()

def Display_product_list():
    productlist.show_product_list()

def purchase_Entry():
    purchaseEntry.Display_purchase_Entry()

def Display_purchase_list():
    purchaselist.show_purchase_data()

def customer_Entry():
    customerEntry.Display_customer_Entry()

def Display_customer_list():
    customerlist.show_customer_list()

def sales_Entry():
    salesEntry.Display_sales_Entry()

def Display_sales_list():
    saleslist.diplay_sales_list()

def Display_Stock_list():
    print("Button clicked")                                    

root.title("Janta Grocery Application")

label = Label(root, text="Janta grocery store", font=("Arial", 35, "bold"))
label.grid(row=0,column=0, columnspan=3)

button1 = Button(root, text="Supplier Entry", font=("Arial", 20, "bold"), command=Supplier_Entry)
button1.grid(row=2, column=0, padx=20, pady=20)

button2 = Button(root, text="Supplier list", font=("Arial", 20, "bold"), command=Display_Supplier_list)
button2.grid(row=2, column=1, padx=20, pady=20)

button3 = Button(root, text="Product Entry", font=("Arial", 20, "bold"), command=product_Entry)
button3.grid(row=3, column=0, padx=20, pady=20)

button4 = Button(root, text="Product list", font=("Arial", 20, "bold"), command=Display_product_list)
button4.grid(row=3, column=1, padx=20, pady=20)

button5 = Button(root, text="purchase Entry", font=("Arial", 20, "bold"), command=purchase_Entry)
button5.grid(row=4, column=0, padx=20, pady=20)

button6 = Button(root, text="Purchase list", font=("Arial", 20, "bold"), command=Display_purchase_list)
button6.grid(row=4, column=1, padx=20, pady=20)

button7 = Button(root, text="Customer Entry", font=("Arial", 20, "bold"), command=customer_Entry)
button7.grid(row=5, column=0, padx=20, pady=20)

button8 = Button(root, text="Customer list", font=("Arial", 20, "bold"), command=Display_customer_list)
button8.grid(row=5, column=1, padx=20, pady=20)

button11 = Button(root, text="Sales Entry", font=("Arial", 20, "bold"), command=sales_Entry)
button11.grid(row=6, column=0, padx=20, pady=20)

button12 = Button(root, text="Sales list", font=("Arial", 20, "bold"), command=Display_sales_list)
button12.grid(row=6, column=1, padx=20, pady=20)

button13 = Button(root, text="Stock list", font=("Arial", 20, "bold"), command=Display_Stock_list)
button13.grid(row=7, column=0,columnspan=2, padx=20, pady=20)


root.mainloop()