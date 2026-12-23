from tkinter import *
from tkinter import ttk
def show_supplier_list():
    su_list = Tk()
    su_list.title("Supplier List")

    heading1 = Label(su_list, text="Supplier List", font=("Arial", 30, "bold"), fg="blue")
    heading1.grid(row=0, column=0, pady=10)

    mycolumns = ["Supplier ID", "Supplier Name", "Contact Number", "Address", "City"]

    tree1 = ttk.Treeview(su_list, columns=mycolumns, show="headings", height=5)

    # Create columns
    tree1.column("Supplier ID", anchor=CENTER, width=100)
    tree1.column("Supplier Name", anchor=CENTER, width=150)
    tree1.column("Contact Number", anchor=CENTER, width=150)
    tree1.column("Address", anchor=CENTER, width=200)
    tree1.column("City", anchor=CENTER, width=120)

    # Create headings
    tree1.heading("Supplier ID", text="Supplier ID")
    tree1.heading("Supplier Name", text="Supplier Name")
    tree1.heading("Contact Number", text="Contact Number")
    tree1.heading("Address", text="Address")
    tree1.heading("City", text="City")

    tree1.grid(row=1, column=0, padx=5, pady=5)

    b=Button(su_list,text="E X I T",command=su_list.destroy,bg="red")
    b.grid(row=2,column=0,padx=20,pady=20,sticky="nsew")

    su_list.mainloop()
