import tkinter as tk
from pathlib import Path
from tkinter import messagebox
import random

root = tk.Tk()
root.title("Alexa, Tell me a Joke ╰(*°▽°*)╯")

# app logo
logo_image = tk.PhotoImage(file=Path(__file__).parent / "button.png")
root.iconphoto(True, logo_image)

root.geometry("480x600")
root.resizable(False, False)

root.mainloop()     