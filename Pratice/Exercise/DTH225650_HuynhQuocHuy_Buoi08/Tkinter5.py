from tkinter import *

window = Tk()

window.title("Demo Lable: ")
Label(window,
      text= "Python Develop.",
      justify= CENTER,
      relief= SUNKEN).pack(pady=10)
filephoto = ('F:\Study\Programming_With_Python\Project_Learning\DTH225650_HuynhQuocHuy_Buoi08\python.png')
photo = PhotoImage(filephoto)
Label(window,image=photo,relief=RAISED).pack(side=LEFT,padx=5)
window.resizable(height=True,width=True)
window.minsize(height=True,width=True)

window.mainloop()