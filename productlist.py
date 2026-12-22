from tkinter import *
from tkinter import ttk
def show_product_list():
    def submit_Button():
        pass
    root = Tk()
    root.title("Product List")

    heading1 = Label(root,text="Product List",font=("Arial", 30, "bold"),fg="blue")
    heading1.grid(row=0, column=0, pady=10)

    mycolumns = ["Product ID", "Product Name", "Category", "Price"]

    tree1 = ttk.Treeview(root,columns=mycolumns,show="headings",height=5)

    # Create columns
    tree1.column("Product ID", anchor=CENTER, width=100)
    tree1.column("Product Name", anchor=CENTER, width=150)
    tree1.column("Category", anchor=CENTER, width=150)
    tree1.column("Price", anchor=CENTER, width=100)


    # Create headings
    tree1.heading("Product ID", text="Product ID")
    tree1.heading("Product Name", text="Product Name")
    tree1.heading("Category", text="Category")
    tree1.heading("Price", text="Price")


    tree1.grid(row=1, column=0, padx=5, pady=5)

    b=Button(root,text="Show Data",command=submit_Button)
    b.grid(row=2,column=0)

    root.mainloop()