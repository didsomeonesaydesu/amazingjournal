from datetime import datetime
import tkinter as tk
from tkinter.scrolledtext import ScrolledText
from tkinter import filedialog
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
ENTRIES_DIR = os.path.join(BASE_DIR, "journal_entries")

os.makedirs(ENTRIES_DIR, exist_ok=True)
def open_dialog():

    def save_to_file():

        user_text = text_box.get("1.0", "end-1c")
        current_time = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    
        filename = f"{current_time}.txt"
        full_path = os.path.join(ENTRIES_DIR, filename)

        with open(full_path, "w", encoding="utf-8") as file:
            file.write(user_text)
    
    def open_file():
        file_path = filedialog.askopenfilename(
         initialdir=ENTRIES_DIR,
         title="Select an Entry",
         filetypes=[("Entries", "*.txt"), ("All Files", "*.*")]
        )
    
        if file_path:
           with open(file_path, "r", encoding="utf-8") as file:
             content = file.read()

             text_box2.delete("1.0", tk.END)
             text_box2.insert("1.0", content)

    
    root = tk.Tk()
    root.title("Entries")
    root.geometry("450x700")
    root.configure(bg="pink")
    root.resizable(False, False)

    label = tk.Label(root, text="Time to write ❤︎⁠" , font=("Crafty Girls", 24, "bold"))
    label.pack(pady=0)
    label.configure(bg="pink")

    button = tk.Button(root, text="Add new", command=save_to_file)
    button.pack(pady=10)
    button.config(bg="Hot Pink")
    
    text_box = tk.Text(root, width=40, height=5)
    text_box.pack(pady=10)
    
    label = tk.Label(root, text="View Past entries ❤︎⁠" , font=("Crafty Girls", 24, "bold"))
    label.pack(pady=0)
    label.configure(bg="pink")
    
    open_button = tk.Button(root, text="Open an Entry!", command=open_file)
    open_button.pack(pady=10)
    open_button.config(bg="Hot Pink")

    text_box2 = ScrolledText(root, wrap="word", width=40, height=18)
    text_box2.pack(pady=10)
    root.mainloop()

if __name__ == "__main__":
    open_dialog()

