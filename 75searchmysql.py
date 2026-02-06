import mysql.connector

mydb = mysql.connector.connect(
  host="localhost",
  user="root",
  password="Root1234",
  database="mydatabase"
)
if mydb.is_connected():
    print("Connected to MySQL database")
    mycursor = mydb.cursor()
    sid=input("Enter user sid : ")
    sql = "SELECT * FROM users WHERE sid = "+sid

    mycursor.execute(sql)

    myresult = mycursor.fetchall()
    for x in myresult:
        print("Name:",x[0],"\n","age:",x[1])




