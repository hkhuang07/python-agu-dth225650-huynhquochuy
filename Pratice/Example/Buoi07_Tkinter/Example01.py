from tkinter import Tk,Menu
root = Tk()

menubar = Menu(root)
file_menu = Menu(menubar, tearoff=0)
file_menu.add_command(label="Open")
file_menu.add_command(label="Save")
file_menu.add_separator()
file_menu.add_command(label="Exit",command=root.quit)

menubar.add_cascade(label="File",menu=file_menu)
root.config(menu=menubar)


root.mainloop()