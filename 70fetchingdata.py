import mysql.connector

mydb=mysql.connector.connect(host="localhost",user="root", password ="", database="mydatabase")


if mydb.is_connected():
    print("Connected to MySQL database")
    cursor=mydb.cursor()
    q="select * from users"

    cursor.execute(q)
    res=cursor.fetchall()
    for row in res:
        print("Id is ",row[0],"Name is",row[1],"Age is",row[2])
    if cursor.rowcount == 0:
              print("Table is empty.") 
    else:
        print(cursor.rowcount,"Users Processed")

else:
    print("Error in connection.")


    
