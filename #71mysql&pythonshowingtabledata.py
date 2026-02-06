#71MySQL&Pythonshowingtabledata

import mysql.connector
contessa=mysql.connector.connect(host="localhost",user="root",password="froot",database="users.csv")

if con.is_connected():
    q="select*from users"
    cur=contessooo.cursor()
    cur.execute(q)

    for row in res:
        print(row)
else:
    print("Error in connection.")
    
