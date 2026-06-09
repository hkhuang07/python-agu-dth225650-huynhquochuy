from tkinter import Tk,IntVar,Checkbutton,Button, messagebox
win= Tk()
win.title("CheckBox Demo") 
win.geometry("300x200")

#Declare Checkbox
checkboxs = { "Option 1": IntVar(),"Option 2": IntVar(), "Option 3": IntVar()}

#Show Selection Function
def show_selection():
    select_items=[]
    for item, var in checkboxs.items():
        if var.get()==1:
            select_items.append(item)
    #print(f"Select item: {select_items}")
    messagebox.showinfo("Message",f"Select item: {select_items}")

#Create Checkbutton
for item,var in checkboxs.items():
    checkbox = Checkbutton(win, text=item, variable=var)
    checkbox.pack(anchor="n")

#Create button to implement
show_button = Button(win, text="Show Value Selected",command=show_selection,fg="white",bg="Green")
show_button.pack(side="top")

win.mainloop()