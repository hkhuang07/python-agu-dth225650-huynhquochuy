from tkinter import Tk,Label

win=Tk()
win.title("Pack Example")

label1 = Label(win,text="Label 1")
label1.pack()

label2 = Label(win,text="Label 2")
label2.pack()

label3 = Label(win,text="Label 3")
label3.pack()

label4 = Label(win,text="Label 4")
label4.pack()

win.mainloop()