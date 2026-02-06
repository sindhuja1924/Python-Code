import tkinter as tk
from tkinter import Button
from validateUser import validateUser
def greet():
    n=nam.get()
    p=pw.get()
    validateUser(n,p)
    if validateUser:
        lres.config(text="Welcome " + n)
    else:
        lres.config(text="Invalid username or password.")

def greet2():
    n=nam.get()
    lres.configure(text="Bye"+n)

parent = tk.Tk()#parentisavariablename
parent.geometry("400x250")
parent.title("Login Form")

nam_label = tk.Label (parent, text = "NAME : ")
nam_label.place(x=10, y=50)
nam = tk.Entry(parent)
nam.place(x=90,y=50)

pw_label = tk.Label(parent, text = "PASSWORD: ")
pw_label.place(x=10, y=100)
pw = tk.Entry(parent,show="*")
pw.place(x=90,y=100)

lres = tk.Label(parent, text = 'MESSAGE')
lres.place(x = 90, y = 200)

tfv = tk.Label(parent, text = "Thanks For Visiting")
tfv.place(x = 150, y=230)

b1 = tk.Button(parent, text="Login", command=greet)
b1.place(x=30,y=140)
b2 = tk.Button(parent, text="Logout", command=greet2)
b2.place(x=100,y=140)





parent.mainloop()

            

