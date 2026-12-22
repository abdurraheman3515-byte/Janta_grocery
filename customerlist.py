from tkinter import *
from tkinter import ttk

def show_customer_list():
    def submit_Button():
        pass
    root = Tk()
    root.title("Customer List")

    heading1 = Label(root,text="Customer List",font=("Arial", 30, "bold"),fg="blue")
    heading1.grid(row=0, column=0, pady=10)

    mycolumns = ["Customer ID", "Customer name", "phone", "address", "email"]
    tree1 = ttk.Treeview(root,columns=mycolumns,show="headings",height=5)

    tree1.column("Customer ID", anchor=CENTER, width=100)
    tree1.column("Customer name", anchor=CENTER, width=150)
    tree1.column("phone", anchor=CENTER, width=100)
    tree1.column("address", anchor=CENTER, width=150)
    tree1.column("email", anchor=CENTER, width=150)

    tree1.heading("Customer ID", text="Customer ID")
    tree1.heading("Customer name", text="Customer Name")
    tree1.heading("phone", text="Phone")
    tree1.heading("address", text="Address")
    tree1.heading("email", text="Email")

    tree1.grid(row=1, column=0, padx=5, pady=5)

    b=Button(root,text="Submit",command=submit_Button)
    b.grid(row=2,column=0)

    root.mainloop()