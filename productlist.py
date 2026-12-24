from tkinter import *
from tkinter import ttk
from db_script import con
def show_product_list():
   
    pr_list = Tk()
    pr_list.title("Product List")

    heading1 = Label(pr_list,text="Product List",font=("Arial", 30, "bold"),fg="blue")
    heading1.grid(row=0, column=0, pady=10)

    mycolumns = ["Product ID", "Product Name", "Category", "Price"]

    tree1 = ttk.Treeview(pr_list,columns=mycolumns,show="headings",height=5)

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
    cursor1 = con.cursor()
    q = '''
    SELECT product_id, product_name, category, price FROM products
    '''
    cursor1.execute(q)
    records = cursor1.fetchall()
    for l in records:
        tree1.insert("", END, values=l)

    cursor1.close()

    b=Button(pr_list,text="E X I T",command=pr_list.destroy,bg="red")
    b.grid(row=2,column=0,padx=20,pady=20,sticky="nsew")

    pr_list.mainloop()