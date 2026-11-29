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

# background image
background_image = tk.PhotoImage(file=Path(__file__).parent / "joketeller.png")
background_label = tk.Label(root, image=background_image)
background_label.place(x=0, y=0, relwidth=1, relheight=1)

# -=- widgets -=-
alexaTitle= tk.Label(text="Alexa's Jokes !", font=("Comic Sans MS", 20, "bold"), bg="#F20009", fg="#ffffff")
alexaTitle.place(x=140, y=40)

joke_placeholder = tk.Label(text="click buttons for funny ahh jokes! XD", wraplength=240, font=("Comic Sans MS",12), bg="#ffffff")
joke_placeholder.place(x=20 ,y=205)

punchline_placeholder = tk.Label(text="", wraplength=250, font=("Comic Sans MS",12), bg="#ffffff")
punchline_placeholder.place(x=20 ,y=280)

root.mainloop()     