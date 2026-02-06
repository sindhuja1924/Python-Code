import mysql.connector

con=mysql.connector.connect(host="localhost",user"root",password="xyz",db="testdb")

if con.is_connected():
    q="select * from test_res"
    cur=con.cursor()
    cur.execute(q)
    res=cur.fetchall()
    for row in res:
        print("Id is ",row[0]."Name is",row[1],"Age is",row[2]
    if cur.rowcount == 0:
              print("Table is empty.") 
    else:
        print(cur.rowcount,"Students Processed")

else:
    print("Error in connection.")
