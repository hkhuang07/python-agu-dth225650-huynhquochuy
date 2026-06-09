from tkinter import Tk,Label

win=Tk()
win.title("Grid Example")

label1 = Label(win,text="Label 1",fg="white",bg="Green")
label1.grid(row=0,column=0)

label2 = Label(win,text="Label 2",fg="white",bg="Blue")
label2.grid(row=0,column=1)

label3 = Label(win,text="Label 3",fg="white",bg="Red")
label3.grid(row=1,column=0)

label4 = Label(win,text="Label 4",fg="white",bg="Yellow")
label4.grid(row=1,column=1)

win.mainloop()
