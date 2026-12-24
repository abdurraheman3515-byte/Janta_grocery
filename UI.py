
from tkinter import *
from tkinter import ttk

import SupplierEntry
import Supplierlist
import productEntry
import productlist
import purchaseEntry
import stocklist
import customerEntry
import customerlist
import salesEntry
import saleslist


# ================= MAIN WINDOW =================

root = Tk()
root.title("Janta Grocery | Management System")
root.minsize(750, 550)
root.geometry("950x750")
root.configure(bg="#101A30")


# ================= COLOURS =================

BG = "#101A30"
CARD = "#1B2942"
GOLD = "#D4AF37"
WHITE = "#FFFFFF"
MUTED = "#AAB6CC"


# ================= FUNCTIONS =================

def Supplier_Entry():
    SupplierEntry.Display_Supplier_Entry()


def Display_Supplier_list():
    Supplierlist.show_supplier_list()


def product_Entry():
    productEntry.Display_product_Entry()


def Display_product_list():
    productlist.show_product_list()


def purchase_Entry():
    purchaseEntry.Display_purchase_Entry()


def Display_stock_list():
    stocklist.show_purchase_data()


def customer_Entry():
    customerEntry.Display_customer_Entry()


def Display_customer_list():
    customerlist.show_customer_list()


def sales_Entry():
    salesEntry.Display_sales_Entry()


def Display_sales_list():
    saleslist.diplay_sales_list()


# ================= HEADER =================

header = Frame(root, bg="#172640", height=115)
header.pack(fill=X)
header.pack_propagate(False)

Label(
    header,
    text="♛  JANTA GROCERY",
    font=("Georgia", 30, "bold"),
    bg="#172640",
    fg=GOLD
).pack(pady=(20, 3))

Label(
    header,
    text="SMART INVENTORY & BUSINESS MANAGEMENT",
    font=("Arial", 10, "bold"),
    bg="#172640",
    fg=WHITE
).pack()


# ================= WELCOME =================

Label(
    root,
    text="Welcome to Dashboard",
    font=("Arial", 23, "bold"),
    bg=BG,
    fg=WHITE
).pack(pady=(25, 5))

Label(
    root,
    text="Manage your grocery business easily",
    font=("Arial", 11),
    bg=BG,
    fg=MUTED
).pack(pady=(0, 20))


# ================= BUTTON STYLE =================

style = ttk.Style()
style.theme_use("clam")

style.configure(
    "Royal.TButton",
    font=("Arial", 13, "bold"),
    background=CARD,
    foreground=WHITE,
    borderwidth=1,
    bordercolor=GOLD,
    padding=(15, 18),
    anchor="center"
)

style.map(
    "Royal.TButton",
    background=[
        ("active", GOLD),
        ("pressed", "#B8962E")
    ],
    foreground=[
        ("active", "#101A30"),
        ("pressed", "#101A30")
    ]
)


# ================= DASHBOARD =================

dashboard = Frame(root, bg=BG)

dashboard.pack(
    fill=BOTH,
    expand=True,
    padx=60,
    pady=10
)

dashboard.grid_columnconfigure(0, weight=1)
dashboard.grid_columnconfigure(1, weight=1)


# ================= BUTTON FUNCTION =================

def create_button(parent, text, icon, command, row, col):

    btn = ttk.Button(
        parent,
        text=f"{icon}   {text}",
        style="Royal.TButton",
        command=command
    )

    btn.grid(
        row=row,
        column=col,
        padx=15,
        pady=12,
        sticky="nsew"
    )

    return btn


# ================= ROW 1 =================

create_button(
    dashboard,
    "Supplier Entry",
    "👨‍💼",
    Supplier_Entry,
    0, 0
)

create_button(
    dashboard,
    "Supplier List",
    "📋",
    Display_Supplier_list,
    0, 1
)


# ================= ROW 2 =================

create_button(
    dashboard,
    "Product Entry",
    "📦",
    product_Entry,
    1, 0
)

create_button(
    dashboard,
    "Product List",
    "🛍️",
    Display_product_list,
    1, 1
)


# ================= ROW 3 =================

create_button(
    dashboard,
    "Purchase Entry",
    "🛒",
    purchase_Entry,
    2, 0
)

create_button(
    dashboard,
    "Stock List",
    "📑",
    Display_stock_list,
    2, 1
)


# ================= ROW 4 =================

create_button(
    dashboard,
    "Customer Entry",
    "👥",
    customer_Entry,
    3, 0
)

create_button(
    dashboard,
    "Customer List",
    "📇",
    Display_customer_list,
    3, 1
)


# ================= ROW 5 =================

create_button(
    dashboard,
    "Sales Entry",
    "💰",
    sales_Entry,
    4, 0
)

create_button(
    dashboard,
    "Sales List",
    "📊",
    Display_sales_list,
    4, 1
)


# ================= FOOTER =================

footer = Frame(root, bg="#172640", height=40)
footer.pack(fill=X, side=BOTTOM)
footer.pack_propagate(False)

Label(
    footer,
    text="© 2026 Janta Grocery Management System",
    font=("Arial", 9),
    bg="#172640",
    fg=GOLD
).pack(pady=12)


# ================= RUN APPLICATION =================

root.mainloop()
