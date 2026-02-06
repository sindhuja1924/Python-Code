import mysql.connector

mydb = mysql.connector.connect(
  host="localhost",
  user="root",
  password="Root1234"
)
if mydb.is_connected():
    print("Connected to MySQL Server")
    cursor = mydb.cursor()
    cursor.execute("CREATE DATABASE mynewdatabase")
    mydb.commit()
    mydb.close()



