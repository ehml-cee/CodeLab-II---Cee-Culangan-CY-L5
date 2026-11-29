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

# -=- pulls jokes from file -=-
def joke_loader():
    joke_file = Path(__file__).parent / "randomJokes.txt"
    jokes = []
    with open(joke_file, "r") as file:
        for line in file:
            line = line.strip()
            if line.startswith("- "):
                line = line[2:]
            if "?" in line:
                setup, punchline = line.split("?", 1)
                jokes.append((setup.strip() + "?", punchline.strip()))
    return jokes

try:
    jokes = joke_loader()
except OSError as error:
    jokes = []
    messagebox.showerror(f"Hm? There seems to be a problem.:\n{error}", parent=root)

joke_rn = None

# -=- displays the jokes -=-
def joke_generator():
    global joke_rn
    if not jokes:
        messagebox.showerror("no jokes found :/", parent=root)
        return
    choices = [joke for joke in jokes if joke != joke_rn]
    joke_rn = random.choice(choices or jokes)
    joke_placeholder.config(text=joke_rn[0])
    punchline_placeholder.config(text="")

# -=- displays the punchline of the joke -=-
def punchline_generator():
    if joke_rn is not None:
        punchline_placeholder.config(text=joke_rn[1])

root.mainloop()     