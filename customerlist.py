from tkinter import *
from tkinter import ttk
from db_script import con

def show_customer_list():
        c_list = Tk()
        c_list.title("Customer List")

        heading1 = Label(c_list,text="Customer List",font=("Arial", 30, "bold"),fg="blue")
        heading1.grid(row=0, column=0, pady=10)

        mycolumns = ["Customer ID", "Customer name", "phone", "address", "email"]
        tree1 = ttk.Treeview(c_list,columns=mycolumns,show="headings",height=5)

        tree1.column("Customer ID", anchor=CENTER, width=100)
        tree1.column("Customer name", anchor=CENTER, width=150)
        tree1.column("phone", anchor=CENTER, width=100)
        tree1.column("address", anchor=CENTER, width=150)
        tree1.column("email", anchor=CENTER, width=150)

        tree1.heading("Customer ID", text="Customer No")
        tree1.heading("Customer name", text="Customer Name")
        tree1.heading("phone", text="Phone")
        tree1.heading("address", text="Address")
        tree1.heading("email", text="Email")

        tree1.grid(row=1, column=0, padx=5, pady=5)


        cursor1 = con.cursor()
        q = '''
        SELECT * FROM customers
        '''
        cursor1.execute(q)
        records = cursor1.fetchall()
        for l in records:
           tree1.insert("", END, values=l)

        cursor1.close()

        b=Button(c_list,text="E X I T",command=c_list.destroy,bg="red")
        b.grid(row=2,column=0, padx=20, pady=20,sticky="nsew")

        c_list.mainloop()