from tkinter import messagebox

#messagebox.showinfo("Message","Content Message")
#messagebox.showwarning("Message","Warning")
#messagebox.showerror("Message","Error")
result = messagebox.askyesno("Message","Do you want to exit?")
if result == True:
    messagebox.showinfo("Message","You enter Yes")
else:
    messagebox.showinfo("Message","You enter No")
