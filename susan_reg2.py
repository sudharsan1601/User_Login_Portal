from tkinter import *
sms=Tk()
sms.title("signup")
sms.geometry("1600x800")
sms.config(background="#AFEEEE")
l=Label(sms, text="Phone Number :", font=("Eras Medium ITC",20),background="#AFEEEE")
l.place(x=100,y=100)
e=Entry(sms,font=("Eras Medium ITC",20),background="#708090",width=10)
e.place(x=300,y=100)
rb=Radiobutton(sms,text="male",font= ("Eras Medium ITC",20),value=0)
rb.place(x=100,y=200)
rb1=Radiobutton(sms,text="female", font=("Eras Medium ITC",20),value=1)
rb1.place(x=300,y=200)
l=Label(sms, text="Place:", font=("Eras Medium ITC",20),background="#AFEEEE")
l.place(x=100,y=300)

def fun2():
    sms.destroy()










sms.mainloop()