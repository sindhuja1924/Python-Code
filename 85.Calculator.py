import tkinter as tk
from tkinter import Button

def add():
    n1=eval(t1_ent.get())
    n2=eval(t2_ent.get())
    res=n1+n2
    lres.config(text="Sum is "+str(res))
    
    
def product():
    n1=eval(t1_ent.get())
    n2=eval(t2_ent.get())
    res=n1*n2
    lres.config(text="Product is "+str(res))

def difference():
    n1=eval(t1_ent.get())
    n2=eval(t2_ent.get())
    res=n1-n2
    lres.config(text="Difference is "+str(res))

def division():
    n1=eval(t1_ent.get())
    n2=eval(t2_ent.get())
    res=n1/n2
    lres.config(text="Quotient is "+str(res))

top=tk.Tk()
top.geometry("600x500")
top.title("Calculator")
hwd=tk.Label(top,text="My Calculator")
hwd.grid(row=1,column=1,columnspan=4)

t1=tk.Label(top,text="Number 1")
t1.grid(row=3,column=0)

t2=tk.Label(top,text="Number 2")
t2.grid(row=4,column=0)

t1_ent=tk.Entry(top,width=10)
t1_ent.grid(row=3,column=2,columnspan=10)

t2_ent=tk.Entry(top,width=10)
t2_ent.grid(row=4,column=2,columnspan=10)

b1 = tk.Button(top,text="+",command=add,font=('Arial,Bold',20))
b2 = tk.Button(top,text="-",command=difference,font=('Arial,Bold',20))
b3 = tk.Button(top,text="*",command=product,font=('Arial,Bold',20))
b4 = tk.Button(top,text="/",command=division,font=('Arial,Bold',20))

#b1.place(x=100,y=110)
b1.grid(row=6,column=4)

#b2.place(x=120,y=110)
b2.grid(row=6,column=8)

b3.place(x=100,y=110)
b3.grid(row=8,column=4)

#b4.place(x=120,y=110)
b4.grid(row=8,column=8)

res = tk.Label(top, text="RESULT")
res.grid(row=12, column=2)

lres = tk.Label(top)
lres.grid(row=12, column=6)

top.mainloop()












    
