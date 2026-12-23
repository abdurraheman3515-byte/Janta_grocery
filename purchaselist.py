from tkinter import *
from tkinter import ttk
def show_purchase_data():
   
    pu_list = Tk()
    pu_list.title("Purchase List")

    heading1 = Label(pu_list,text="Purchase List",font=("Arial", 30, "bold"),fg="blue")
    heading1.grid(row=0, column=0, pady=10)

    mycolumns = ["Purchase ID", "Supplier Name", "Product Name", "Quantity", "Purchase Date"]

    tree1 = ttk.Treeview(pu_list,columns=mycolumns,show="headings",height=5)

    # Create columns
    tree1.column("Purchase ID", anchor=CENTER, width=100)
    tree1.column("Supplier Name", anchor=CENTER, width=150)
    tree1.column("Product Name", anchor=CENTER, width=150)
    tree1.column("Quantity", anchor=CENTER, width=100)
    tree1.column("Purchase Date", anchor=CENTER, width=150)

    # Create headings
    tree1.heading("Purchase ID", text="Purchase ID")
    tree1.heading("Supplier Name", text="Supplier Name")
    tree1.heading("Product Name", text="Product Name")
    tree1.heading("Quantity", text="Quantity")
    tree1.heading("Purchase Date", text="Purchase Date")

    tree1.grid(row=1, column=0, padx=5, pady=5)

    b=Button(pu_list,text="E X I T",command=pu_list.destroy,bg="red")
    b.grid(row=2,column=0,padx=20,pady=20,sticky="nsew")

    pu_list.mainloop()