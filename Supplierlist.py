
from tkinter import *
from tkinter import ttk
from db_script import con

def show_supplier_list():

    su_list = Tk()
    su_list.title("Supplier List")
   
    heading1 = Label(su_list,text="Supplier List",font=("Arial", 30, "bold"),fg="blue")
    heading1.grid(row=0, column=0, pady=10)

    mycolumns = ("supplier_No","supplier_name","company_name","phone", "address","email")

    tree1 = ttk.Treeview(su_list,columns=mycolumns,show="headings",height=10)

    tree1.column("supplier_No", anchor=CENTER, width=150)
    tree1.column("supplier_name", anchor=CENTER, width=150)
    tree1.column("company_name", anchor=CENTER, width=150)
    tree1.column("phone", anchor=CENTER, width=120)
    tree1.column("address", anchor=CENTER, width=200)
    tree1.column("email", anchor=CENTER, width=200)

    tree1.heading("supplier_No", text="Supplier No")
    tree1.heading("supplier_name", text="Supplier Name")
    tree1.heading("company_name", text="Company Name")
    tree1.heading("phone", text="Phone")
    tree1.heading("address", text="Address")
    tree1.heading("email", text="Email")

    tree1.grid(row=1, column=0, padx=5, pady=5)

    cursor1 = con.cursor()

    q = '''
    SELECT *FROM suppliers
    '''

    cursor1.execute(q)
    records = cursor1.fetchall()

    for record in records:
        tree1.insert("", END, values=record)

    cursor1.close()

    b = Button(su_list,text="E X I T",command=su_list.destroy,bg="red",fg="white")
    b.grid(row=2, column=0, padx=20, pady=20, sticky="nsew")

    su_list.mainloop()
