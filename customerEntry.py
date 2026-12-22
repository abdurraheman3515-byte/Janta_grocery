from tkinter import *
from db_script import con
from tkinter import messagebox


def Display_customer_Entry():

    root = Tk()
    root.title("Customer Entry")
    
    def submit_button():

        cname = CustomerName.get()
        phone = Phone.get()
        address = Address.get()
        email = EMail.get()

        if cname == "" or phone == "" or email == "":
            messagebox.showerror("Error","Customer Name, Phone and Email are Compulsory!")
            return

        else:
            cursor1 = con.cursor()

            p = """
            INSERT INTO customers
            (customer_name, phone, address, email)
            VALUES (%s, %s, %s, %s)
            """

            cursor1.execute(p,(cname, phone, address, email))
            con.commit()
            messagebox.showinfo("Success","Customer added successfully!")
            cursor1.close()

            CustomerName.delete(0, END)
            Phone.delete(0, END)
            Address.delete(0, END)
            EMail.delete(0, END)

    label = Label(root,text="Entry Customer Details",font=("Arial", 35, "bold"))
    label.grid(row=0, column=0, columnspan=2, padx=5, pady=10)

    label1 = Label(root,text="Customer Name:",font=("Arial", 20, "bold"))
    label1.grid(row=1, column=0, padx=5, pady=5)

    CustomerName = Entry(root, font=("Arial", 18))
    CustomerName.grid(row=1, column=1, padx=5, pady=5)

    label2 = Label(root,text="Phone:",font=("Arial", 20, "bold"))
    label2.grid(row=2, column=0, padx=5, pady=5)

    Phone = Entry(root, font=("Arial", 18))
    Phone.grid(row=2, column=1, padx=5, pady=5)

    label3 = Label(root,text="Address:",font=("Arial", 20, "bold"))
    label3.grid(row=3, column=0, padx=5, pady=5)

    Address = Entry(root, font=("Arial", 18))
    Address.grid(row=3, column=1, padx=5, pady=5)

    label4 = Label(root,text="E-Mail:",font=("Arial", 20, "bold"))
    label4.grid(row=4, column=0, padx=5, pady=5)

    EMail = Entry(root, font=("Arial", 18))
    EMail.grid(row=4, column=1, padx=5, pady=5)

    button = Button(root,text="Submit",font=("Arial", 20, "bold"),command=submit_button)
    button.grid(row=5, column=1, padx=5, pady=15)