from tkinter import *
window = Tk()

window.title("Python Develope")
window.geometry('360x200')
lbl = Label(window, text = 'Hello')
lbl.grid(column=0,row=0)

#Function when Click on button
def Clicked():
    lbl.configure(text="Button was clicked!!")

# Call clicked fuction when button had been clicked
btn = Button(window, text="Click Me", command=Clicked)
btn.grid(column=1,row=0)

window.mainloop()