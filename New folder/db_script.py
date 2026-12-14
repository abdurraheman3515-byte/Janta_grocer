import mysql.connector
con=mysql.connector.connect(
        host="localhost",
        user="root",
        password="bismillah",
        database="Janta_grocers"
      
    )
    


mycursor=con.cursor()
'''
mycursor.execute("CREATE DATABASE Janta_grocers")
mycursor.execute("USE Janta_grocers")
for x in mycursor:
     print(x)
'''
mycursor.execute("USE Janta_grocers")

mycursor.execute("""
    CREATE TABLE IF NOT EXISTS Products (
        product_id INT Auto_INCREMENT PRIMARY KEY ,
        product_name VARCHAR(50),
        price INT NOT NULL,
        Categori INT NOT NULL
    )
""")

mycursor.execute("SHOW TABLES")
for table in mycursor.fetchall():
    print(table)

mycursor.execute("SHOW COLUMNS FROM Products")
for column in mycursor.fetchall():
    print(column)




mycursor.execute("""
    CREATE TABLE IF NOT EXISTS Customer (
    Customer_id INT AUTO_INCREMENT PRIMARY KEY,
    Customer_name VARCHAR(50) NOT NULL,
    Customer_email VARCHAR(100),
    Customer_phone VARCHAR(15),
    Customer_address VARCHAR(150)
    )
""")

mycursor.execute("SHOW TABLES")
for table in mycursor.fetchall():
    print(table)

mycursor.execute("SHOW COLUMNS FROM Customer")
for column in mycursor.fetchall():
    print(column)
con.commit()




mycursor.execute("""
    CREATE TABLE IF NOT EXISTS Supplier (
    Supplier INT AUTO_INCREMENT PRIMARY KEY,
    Supplier_name VARCHAR(50) NOT NULL,
    Supplier_email VARCHAR(100),
    Supplier_phone VARCHAR(15),
    Supplier_address VARCHAR(150)
    )
""")

mycursor.execute("SHOW TABLES")
for table in mycursor.fetchall():
    print(table)

mycursor.execute("SHOW COLUMNS FROM Supplier")
for column in mycursor.fetchall():
    print(column)
con.commit()










