import mysql.connector

mydb = mysql.connector.connect(
  host="localhost",
  user="root",
  password="",
  database="mydatabase"
)
if mydb.is_connected():
    print("Connected to MySQL database")
    cursor=mydb.cursor()
    sid=int(input("Enter sid of user to be update:"))
    name=input("Enter new name : ")
    age=int(input("Enter new age : "))
    sql = "UPDATE users SET name = %s , age= %s WHERE sid = %s"
    values = (name, age, sid)
    cursor.execute(sql,values)
    res=cursor.fetchall()
    print(res)



    mydb.commit()

    print(cursor.rowcount, "record(s) affected")
