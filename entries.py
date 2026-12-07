import tkinter as tk

def open_dialog():
    root = tk.Tk()
    root.title("Entries")
    root.geometry("600x300")
    root.configure(bg="pink")
    root.resizable(False, False)

    label = tk.Label(root, text="Entries!!!" , font=("Crafty Girls", 24, "bold"))
    label.pack(pady=0)
    label.configure(bg="pink")

    button = tk.Button(root, text="Add new", command=open_dialog)
    button.pack(pady=5)
    button.config(bg="Hot Pink")
    
    listbox = tk.Listbox(root, height= 20, width = 25, bg= "white",)
    listbox.insert(tk.END, "New Item")
    label.pack(pady=5)
    listbox.pack()

    root.mainloop()
if __name__ == "__main__":
    open_dialog()

