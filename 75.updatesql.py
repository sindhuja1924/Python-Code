import mysql.connector

mydb = mysql.connector.connect(
  host="localhost",
  user="root",
  password="Root1234",
  database="mydatabase"
)

print("Connected to my sql server.")

mycursor = mydb.cursor()

sql = "UPDATE customers SET address = 'Canyon 123' WHERE address = '123 Main St'"

mycursor.execute(sql)

mydb.commit()

print(mycursor.rowcount, "record(s) affected")

