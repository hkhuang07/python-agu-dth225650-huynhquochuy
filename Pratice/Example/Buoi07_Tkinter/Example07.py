from tkinter import Tk,Label,Entry,Button,StringVar,messagebox
root = Tk()
root.title("Tkinter Demo") 
root.geometry("300x200")

def Click():
    username = "hk.huang"
    passwork = "413"
    user = entry1_var.get()
    pawk = entry2_var.get()
    if(username == user and passwork == pawk):
        messagebox.showinfo("Message","LogIn Success")
    else:
        messagebox.showinfo("Message","LogIn Faild, User Name or Passwork is Incorrect")


label1 = Label(root, text="Name:")
label1.grid(row=0,column=0,padx=10,pady=10)

entry1_var = StringVar()
entry1= Entry(root,textvariable=entry1_var)
entry1.grid(row=0,column=1,padx=0,pady=0)

label2 = Label(root, text="Passwork:")
label2.grid(row=1,column=0,padx=10,pady=10)

entry2_var = StringVar()
entry2= Entry(root,textvariable=entry2_var,show="*")
entry2.grid(row=1,column=1,padx=10,pady=10)

buttton = Button(root,text="Submit",command=Click)
buttton.grid(row=2,column=2,padx=10,pady=10)





root.mainloop()

