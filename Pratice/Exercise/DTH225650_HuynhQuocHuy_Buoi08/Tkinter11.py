from tkinter import *
from tkinter import messagebox

window = Tk()
window.title("Python Develop")
window.geometry('360x200')

def Clicked():
    messagebox.showinfo('Message title','Message content')

btn = Button(window, text='Click here', command=Clicked)
btn.grid(column=0,row=0)    

window.mainloop()