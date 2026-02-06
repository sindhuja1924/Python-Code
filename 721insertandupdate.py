import mysql.connector

mydb = mysql.connector.connect(
  host="localhost",
  user="root",
  password="Root1234",
  database="mydatabase"
)

if mydb.is_connected():
  print("Connected to MySQL server")
  n=int(input("Press 1 -Add 2 - Update"))
  if n==1:
    sid = input("Enter the SID")
    name = input("Enter the name")
    age = input("Enter the age")
    q = "insert into users (sid, name, age) values (%s, %s, %s)"
    val = (sid, name, age)
    c1 = mydb.cursor()
    c1.execute(q, val)
    mydb.commit()
    print("Data added successfully")
