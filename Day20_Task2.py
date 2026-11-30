import tkinter as tk
from tkinter import *
from tkinter import messagebox

a = tk.Tk()
a.geometry("1400x900")
a.title("Welcome to Login")
a.config(bg="black")
title = Label(a,text="Welcome to Login Page",font=("Script MT Bold",40),fg="white",bg="black")
title.pack()
name =  Label(a,text="Username",font=("Script MT Bold",20),fg="white",bg="black")
name.place(x=350,y=150)
namedata =  Entry(a,font=("Script MT Bold",20),fg="white",bg="black",width=50)
namedata.place(x=355,y=200)
pwd =  Label(a,text="Password",font=("Script MT Bold",20),fg="white",bg="black")
pwd.place(x=350,y=250)
pwddata =  Entry(a,font=("Script MT Bold",20),fg="white",bg="black",width=50,show="*")
pwddata.place(x=355,y=300)
def verify():
    data1 = namedata.get()
    data2 = pwddata.get()
    if data1=="" or data2=="":
        messagebox.showwarning("Message","Fill All details")
    else:
        messagebox.showinfo("Message","Login Successful")
submit = Button(a,text="Login",font=("Script MT Bold",15),fg="white",bg="black",width=30,command=verify)
submit.place(x=500,y=400)
def reg():
    a.destroy()
    import reg
reg =  Button(a,text="Don't Have an account ?click here to Register Now!",
             font=("Script MT Bold",10),fg="white",bg="black",border=0,command=reg)
reg.place(x=545,y=450)



a.mainloop()
