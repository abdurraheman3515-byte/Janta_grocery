import mysql.connector

con = mysql.connector.connect(
    host="localhost",
    user="root",
    password="bismillah",
    database="grocery"
)

mycursor = con.cursor()
mycursor.execute("USE grocery")


# mycursor.execute('''
#     CREATE TABLE IF NOT EXISTS products (
#         product_id INT AUTO_INCREMENT PRIMARY KEY,
#         product_name VARCHAR(50),
#         price INT,
#         category VARCHAR(50)
#     )
# ''')

# p = '''
# INSERT INTO products (product_name, price, category)
# VALUES (%s, %s, %s)
# '''

# p1 = [
#     ('Sunflower Oil', 150, 'Oil'),
#     ('Basmati Rice', 120, 'Rice'),
#     ('Wheat Flour', 50, 'Flour'),
#     ('Sugar', 45, 'Grocery'),
#     ('Salt', 25, 'Grocery'),
#     ('Tea Powder', 180, 'Beverages'),
#     ('Coffee', 220, 'Beverages'),
#     ('Toor Dal', 160, 'Pulses'),
#     ('Moong Dal', 130, 'Pulses'),
#     ('Chana Dal', 90, 'Pulses'),
#     ('Milk', 30, 'Dairy'),
#     ('Butter', 55, 'Dairy'),
#     ('Biscuits', 20, 'Snacks'),
#     ('Maggi Noodles', 15, 'Snacks'),
#     ('Tomato Ketchup', 90, 'Sauces')
# ]

# mycursor.executemany(p, p1)
# con.commit()
print(mycursor.rowcount, "records inserted successfully in product table")

mycursor.execute("SELECT * FROM products")
for row in mycursor.fetchall():
    print(row)

# mycursor.execute('''
#     CREATE TABLE IF NOT EXISTS customers (
#         customer_id INT AUTO_INCREMENT PRIMARY KEY,
#         customer_name VARCHAR(100) NOT NULL,
#         phone VARCHAR(15),
#         address VARCHAR(255),
#         email VARCHAR(100)
#     )
# ''')

# # Insert customer records
# c = '''
# INSERT INTO customers
# (customer_name, phone, address, email)
# VALUES (%s, %s, %s, %s)
# '''

# c1 = [
#     ('Rahul Sharma', '9876543210', 'Malegaon', 'rahul@gmail.com'),
#     ('Amit Khan', '9876543211', 'Nashik', 'amit@gmail.com'),
#     ('Priya Patil', '9876543212', 'Pune', 'priya@gmail.com'),
#     ('Sahil Shaikh', '9876543213', 'Mumbai', 'sahil@gmail.com'),
#     ('Neha Joshi', '9876543214', 'Dhule', 'neha@gmail.com')
# ]

# mycursor.executemany(c, c1)
# con.commit()
print(mycursor.rowcount, "customers inserted successfully in customer table")

mycursor.execute("SELECT * FROM customers")
for row in mycursor.fetchall():
    print(row)


# mycursor.execute('''
#     CREATE TABLE IF NOT EXISTS suppliers (
#         supplier_id INT AUTO_INCREMENT PRIMARY KEY,
#         supplier_name VARCHAR(100) NOT NULL,
#         company_name VARCHAR(100),
#         phone VARCHAR(15),
#         address VARCHAR(255),
#         email VARCHAR(100)
#     )
# ''')

# s = '''
# INSERT INTO suppliers
# (supplier_name, company_name, phone, address, email)
# VALUES (%s, %s, %s, %s, %s)
# '''

# s1 = [
#     ('Rahul Traders', 'Rahul Wholesale', '9876543210', 'Malegaon', 'rahul@gmail.com'),
#     ('Amit Suppliers', 'Amit Foods', '9876543211', 'Nashik', 'amit@gmail.com'),
#     ('Sharma Agency', 'Sharma Distributors', '9876543212', 'Pune', 'sharma@gmail.com'),
#     ('Patil Enterprises', 'Patil Grocery', '9876543213', 'Dhule', 'patil@gmail.com'),
#     ('Khan Wholesale', 'Khan Trading', '9876543214', 'Mumbai', 'khan@gmail.com')
# ]

# mycursor.executemany(s, s1)
# con.commit()
print(mycursor.rowcount, "suppliers inserted successfully in supplier table")

mycursor.execute("SELECT * FROM suppliers")
for row in mycursor.fetchall():
    print(row)




