from tkinter import *
win = Tk()
win.title("Tkinter Demo") 
win.geometry("300x200")

lbl= Label(win,text="Hello")
lbl.grid(column=0,row=0)

txt=Entry(win,width=10)
txt.grid(column=1,row=0)

txt.focus()

def clicked():
    res = 'Welcome to '+ txt.get()
    lbl.configure(text=res)

btn=Button(win, text="Click Here",command=clicked)
btn.grid(column=2,row=0)

win.mainloop()

