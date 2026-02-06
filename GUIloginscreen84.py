import tkinter as tk
from tkinter import Button

def greet():
    n = nam.get()
    p = pw.get()
    if n == "abc" and p == "123":
        lres.config(text="Welcome " + n)  # Use config, not configure for labels
    else:
        lres.config(text="Invalid Username or Password")

def greet2():
    n = nam.get()
    lres.config(text="Bye " + n)  # Use config

parent = tk.Tk()
parent.geometry("400x250")
parent.title("Login Form")

nam_label = tk.Label(parent, text="NAME : ")  # Give label a distinct name
nam_label.place(x=10, y=50)
nam = tk.Entry(parent)  # Entry is now assigned to 'nam'
nam.place(x=90, y=50)

pw_label = tk.Label(parent, text="PASSWORD: ")  # Distinct name for password label
pw_label.place(x=10, y=100)
pw = tk.Entry(parent, show="*")  # Show asterisks for password
pw.place(x=90, y=100)

lres = tk.Label(parent, text='MESSAGE')
lres.place(x=90, y=200)  # Adjusted placement

tfv = tk.Label(parent, text="Thanks For Visiting")
tfv.place(x=150, y=230) # Adjusted placement

b1 = tk.Button(parent, text="Login", command=greet)  # Correct command call
b1.place(x=30, y=140)
b2 = tk.Button(parent, text="Logout", command=greet2)  # Correct command call
b2.place(x=100, y=140)

parent.mainloop()
