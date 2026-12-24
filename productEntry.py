from tkinter import *
#from db_script import con
from tkinter import messagebox


def Display_product_Entry():

    root = Tk()
    root.title("Product Entry")
    

    def submit_button():

        pname = productname.get()
        pcat = productcategory.get()
        pprice = productprice.get()

        if pname == "" or pcat == "" or pprice == "":
            messagebox.showerror("Error", "All fields are Compulsory!")
            return

        else:
            cursor1 = con.cursor()

            p = """
            INSERT INTO products
            (product_name, category, price)
            VALUES (%s, %s, %s)
            """

            cursor1.execute(p, (pname, pcat, pprice))
            con.commit()
            messagebox.showinfo("Success","Product added successfully!")

            cursor1.execute("SELECT * FROM products")
            for row in cursor1.fetchall():
                print(row)

            productname.delete(0, END)
            productcategory.delete(0, END)
            productprice.delete(0, END)

            cursor1.close()

    label = Label(root,text="Product Entry",font=("Arial", 35, "bold"))
    label.grid(row=0, column=0, columnspan=2, padx=5, pady=5)

    label2 = Label(root,text="Product Name:",font=("Arial", 20, "bold"))
    label2.grid(row=2, column=0, padx=5, pady=5)

    productname = Entry(root, font=("Arial", 20, "bold"))
    productname.grid(row=2, column=1, padx=5, pady=5)

    label3 = Label(root,text="Category:",font=("Arial", 20, "bold"))
    label3.grid(row=3, column=0, padx=5, pady=5)

    productcategory = Entry(root, font=("Arial", 20, "bold"))
    productcategory.grid(row=3, column=1, padx=5, pady=5)

    label4 = Label(root,text="Price:",font=("Arial", 20, "bold"))
    label4.grid(row=4, column=0, padx=5, pady=5)

    productprice = Entry(root, font=("Arial", 20, "bold"))
    productprice.grid(row=4, column=1, padx=5, pady=5)

    button = Button(root,text="Submit",font=("Arial", 20, "bold"),command=submit_button)
    button.grid(row=5, column=1, padx=5, pady=5)