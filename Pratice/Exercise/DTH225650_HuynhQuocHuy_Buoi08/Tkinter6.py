from tkinter import *
window=Tk()

window.title("Python Develop")
window.geometry('350x200')
lbl = Label(window, text="Hello")
lbl.grid(column=0, row=0)
#Add button ClickMe
#Implement button position background and text color
btn= Button(window, text="Click Me",bg='orange',fg='red')
btn.grid(column=1,row=0)

window.mainloop()