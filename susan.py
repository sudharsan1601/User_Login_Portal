from tkinter import *
from tkinter import messagebox
import pylab as p

sms=Tk()
sms.title("PROJECT")
sms.geometry("1600x800")
sms.config(background="#87CEEB")
l=Label(sms,text="LOGIN",font=("Eras Bold ITC",50),background="#87CEEB",foreground="#000080")
l.place(x=520,y=50)
l1=Label(sms,text="USER NAME:",font=("Eras Medium ITC",20),background="#87CEEB")
l1.place(x=470,y=250)
e=Entry(sms,font=("Eras Medium ITC",20),background="#708090",width=9)
e.place(x=670,y=250)
l2=Label(sms,text="PASSWORD:",font=("Eras Medium ITC",20),background="#87CEEB")
l2.place(x=470,y=350)
e1=Entry(sms,font=("Eras Medium ITC",20),background="#708090",width=4,show="*")
e1.place(x=670,y=350)
def demo():
    x=e.get()
    x1=e1.get()
    if x=="" or x1=="":
        messagebox.showwarning("Warning","fill all ")

    else:
            messagebox.showinfo("Message", "Login success")
            sms.destroy()
            import next

def demo1():
    sms.destroy()
    import susan_reg



b=Button(sms,text="SUBMIT",font=("Eras Medium ITC",10),background="#4682B4",width=15,activebackground="white",activeforeground="black",command=demo)
b.place(x=670,y=450)
b1=Button(sms,text="REGISTER",font=("Eras Medium ITC",10),background="#4682B4",width=15,activebackground="white",activeforeground="black",command=demo1)
b1.place(x=470,y=450)
sms.mainloop()
