import tkinter as tk
from tkinter import Button

def check():
    username=nametxt.get()
    password=pwdtxt.get()
    print("username entered:", username)
    print("password entered:",password) 

#window

win = tk.Tk()
win.geometry("400x150")
win.title("Login Form")

#username
name= tk.Label(win, text="User Name")
name.pack()
name.grid(row=0, column=0)
nametxt = tk.Entry(win)
nametxt.grid(row=0,column=1)

#password
pwd=tk.Label(win,text="Password")
pwd.grid(row=1,column=0)
pwdtxt=tk.Entry(win,show='*')
pwdtxt.grid(row=1,column=1)

#login button
btnlogin= tk.Button(win,text="Login",command=check)
btnlogin.grid(row=3,column=1,columnspan=2)

win.mainloop()

check()


