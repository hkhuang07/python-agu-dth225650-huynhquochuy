from tkinter import *
from tkinter.ttk import *

window=Tk()
window.title('Pyhton Develop')
window.geometry('350x200')

#implement CheckBox Status
chk_state = BooleanVar()
chk_state.set(True) #set check state
#Create CheckBox which has status checked
chk = Checkbutton(window, text="Select",var=chk_state)

chk.grid(column=0,row=0)

window.mainloop()