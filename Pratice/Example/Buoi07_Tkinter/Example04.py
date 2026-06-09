from tkinter import Tk,ttk,StringVar,messagebox
win= Tk()
win.title("CheckBox Demo") 
win.geometry("300x200")

def Show_Selection():
    selected_item = combo_var.get()
    messagebox.showinfo("Message",f"Selected item: {selected_item}")

combo_var = StringVar()

combo_box = ttk.Combobox(win,textvariable=combo_var)
combo_box['value']=("Option 1","Option 2","Option 3")
combo_box.pack()

show_button = ttk.Button(win,text='Get Value',command=Show_Selection)
show_button.pack(side='top')

win.mainloop()