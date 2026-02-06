import mysql.connector

mydb = mysql.connector.connect(
  host="localhost",
  user="root",
  password="",
  database="mydatabase"
)
if mydb.is_connected():
    mycursor = mydb.cursor()
    sid =input("Enter your sid of user to be deleted: ")

    sql = "DELETE FROM users WHERE sid = "+ sid
    mycursor.execute(sql)

    mydb.commit()

    print(mycursor.rowcount, "record(s) deleted")