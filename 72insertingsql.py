import mysql.connector

mydb = mysql.connector.connect(
  host="localhost",
  user="root",
  password="",
  database="mydatabase"
)

if mydb.is_connected():
    print("Connected to MySQL server")
    q="insert into users values (191,'Arya',18)"
    cursor = mydb.cursor()
    cursor.execute(q)
    mydb.commit()
    print("Added user")