from tkinter import *

from tkinter.ttk import *
 
window = Tk()
window.title("Python Develop:")
window.geometry('360x200')

#Create Combobox
cmb = Combobox(window)
#declare comnobox value
cmb['values']=(1,2,3,4,5,'Text')
#implement selected value
cmb.current(1) #set the selected item

cmb.grid(column=0,row=0)
#Get combobox selecteditem value by combo.get()

window.mainloop()