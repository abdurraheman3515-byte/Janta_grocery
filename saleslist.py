from tkinter import *
from tkinter import ttk
def diplay_sales_list():
    def Submit_Button():
       pass

    root = Tk()
    root.title("Sales List")

    heading1 = Label(root, text="Sales List", font=("Arial", 30, "bold"), fg="blue")
    heading1.grid(row=0, column=0, pady=10)

    mycolumns = ["Sales ID", "Customer Name", "Product Name", "Quantity", "Sales Date"]

    tree1 = ttk.Treeview(root, columns=mycolumns, show="headings", height=5)

    # Create columns
    tree1.column("Sales ID", anchor=CENTER, width=100)
    tree1.column("Customer Name", anchor=CENTER, width=150)
    tree1.column("Product Name", anchor=CENTER, width=150)
    tree1.column("Quantity", anchor=CENTER, width=100)
    tree1.column("Sales Date", anchor=CENTER, width=150)

    # Create headings
    tree1.heading("Sales ID", text="Sales ID")
    tree1.heading("Customer Name", text="Customer Name")
    tree1.heading("Product Name", text="Product Name")
    tree1.heading("Quantity", text="Quantity")
    tree1.heading("Sales Date", text="Sales Date")

    tree1.grid(row=1, column=0, padx=5, pady=5)

    b=Button(root,text="Show Data",command=Submit_Button)
    b.grid(row=2,column=0)

    root.mainloop()