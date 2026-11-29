import tkinter as tk
from tkinter import ttk, messagebox, simpledialog
from pathlib import Path
from PIL import Image, ImageTk
import json

root = tk.Tk()
root.title("Student Records")
root.geometry("800x550")

logo_path = Path(__file__).parent / "id.png"
logo_image = ImageTk.PhotoImage(Image.open(logo_path))
root.iconphoto(True, logo_image)

columns = {
    "ID": ("Student ID", 100),
    "Name": ("Name", 180),
    "Course Total": ("Course Total", 130),
    "Exam Score": ("Exam Score", 120),
    "Percentage": ("Overall Percentage", 150),
    "Grade": ("Grade", 80)
}

# function to load .json file
def load_students():
    try:
        with open(Path(__file__).parent / "studentMarks.json", "r") as file:
            return json.load(file)["marks"]
    except (FileNotFoundError, json.JSONDecodeError, KeyError):
        return []

#function to save student updates to .json file
def save_students(students):
    with open("studentMarks.json", "w") as file:
        json.dump({"marks": students}, file, indent=4)

# method behind calculating results for the display of records
def calculate_results(student):
    total = sum(student["course"])
    overall = total + int(student["exam"])
    percentage = overall / 160 * 100

    if percentage >= 70:
        grade = "A"
    elif percentage >= 60:
        grade = "B"
    elif percentage >= 50:
        grade = "C"
    elif percentage >= 40:
        grade = "D"
    else:
        grade = "F"

    return total, overall, percentage, grade
root.mainloop()
