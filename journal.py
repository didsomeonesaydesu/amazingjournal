import tkinter as tk
from time import sleep
from entries import open_dialog
from encrypt import check_password
from encrypt import saved_hash
def on_click():
    print("button clicked!")
def submit_password():
    pwd = password_entry.get()
    passcheck = check_password(pwd, saved_hash)
    if passcheck == True:
        label = tk.Label(root, text="ACCESS GRANTED", font=(24))
        label.pack(pady=0)
        label.configure(bg="lime")
        print("CORRECT")
        open_dialog()
        root.destroy()
    else:
        print("WRONG")
        label2 = tk.Label(root, text="ACCESS DENIED", font=(24))
        label2.pack(pady=0)
        label2.configure(bg="red")
        sleep(1)

root = tk.Tk()
root.title("Journal Tech 2000")
root.geometry("600x300")
root.configure(bg="pink")
root.resizable(False, False)

label = tk.Label(root, text="Welcome Journal!!!!" , font=("Crafty Girls", 24, "bold"))
label.pack(pady=40)
label.configure(bg="pink")


password_entry = tk.Entry(root, show="*", width=25)
password_entry.pack(pady=5)

button = tk.Button(root, text="Input Password", command=submit_password)
button.pack(pady=20)
button.config(bg="Hot Pink")


root.mainloop()
