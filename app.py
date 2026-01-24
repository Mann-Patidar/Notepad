from tkinter import *

window = Tk()
window.title("Notepad")
window.geometry("700x500")

Text(window,bg="black",fg="white",height=30,width=90,insertbackground="white",
    insertwidth=2,font=("Consolas", 14)).pack()


menu_bar = Menu(window)


    
# File

class file_manager:
    @staticmethod
    def files(menu_bar,window,new_window):
        
        file_menu = Menu(menu_bar, tearoff=0)

        file_menu.add_command(label="New",command=new_window)
        file_menu.add_command(label="Open")
        file_menu.add_command(label="Save")
        file_menu.add_separator()
        file_menu.add_command(label="Exit", command=window.quit)

        menu_bar.add_cascade(label="File", menu=file_menu)
        


class edit_manager:
    @staticmethod
    def edits(menu_bar,window):
        
        edit_menu = Menu(menu_bar, tearoff=0)

        edit_menu.add_command(label="Cut",command=lambda:window.focus_get().event_generate("<<Cut>>"))
        edit_menu.add_command(label="Copy",command=lambda:window.focus_get().event_generate("<<Copy>>"))
        edit_menu.add_command(label="Paste",command=lambda:window.focus_get().event_generate("<<Paste>>"))

        menu_bar.add_cascade(label="Edit", menu=edit_menu)
        



def new_window():
    win = Toplevel(window)
    win.title("Notepad")
    win.geometry("700x500")

    Text(win,bg="black",fg="white",height=30,width=90,insertbackground="white",
    insertwidth=2,font=("Consolas", 14)).pack()

    menu_bar = Menu(win)
    file_manager.files(menu_bar,window,new_window)
    edit_manager.edits(menu_bar,window)

    win.config(menu=menu_bar)



file_manager.files(menu_bar,window,new_window)
edit_manager.edits(menu_bar,window)
window.config(menu=menu_bar)
window.mainloop()
