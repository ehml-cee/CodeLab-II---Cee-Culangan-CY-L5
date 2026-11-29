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

# function to display students' information
def display_students(students=None):
    for row in student_table.get_children():
        student_table.delete(row)

    for s in students if students is not None else load_students():
        total, overall, percentage, grade = calculate_results(s)
        student_table.insert("", "end", values=(
            s["code"], s["name"], total, s["exam"],
            f"{percentage:.1f}%", grade
        ))
# method for finding student records
def find_student(value):
    return [s for s in load_students()
            if s["code"].lower() == value.lower()
            or s["name"].lower() == value.lower()]

# Id Card pop up
def show_student_card(student):
    total, overall, percentage, grade = calculate_results(student)

    card = tk.Toplevel(root)
    card.title("Student ID Card")
    card.geometry("550x300")
    card.resizable(False, False)
    card.configure(bg="#E8E8E8")

    frame = tk.Frame(card, bg="white", bd=1, relief="solid")
    frame.place(x=25, y=25, width=500, height=200)

    left = tk.Frame(frame, bg="#243B55")
    left.place(x=0, y=0, width=230, height=196)

    tk.Label(left, text=student["name"], font=("Arial", 18, "bold"),
             bg="#243B55", fg="white", wraplength=200).pack(pady=(70, 10))

    tk.Label(left, text=f"ID: {student['code']}", font=("Arial", 12),
             bg="#243B55", fg="white").pack()

    right = tk.Frame(frame, bg="white")
    right.place(x=245, y=10, width=240, height=180)

    tk.Label(right, text="ACADEMIC RESULTS",
             font=("Arial", 13, "bold"), fg="#243B55",
             bg="white").pack(anchor="w", pady=5)

    details = [
        f"Course Total: {total}",
        f"Exam Score: {student['exam']}",
        f"Overall Score: {overall}",
        f"Percentage: {percentage:.1f}%",
        f"Grade: {grade}"
    ]

    for detail in details:
        tk.Label(right, text=detail, font=("Arial", 11),
                 bg="white").pack(anchor="w", pady=3)

# search function
def search_student():
    value = search_entry.get().strip()

    if value in ("", "Enter ID or Name"):
        messagebox.showwarning("Warning", "Please enter a student ID or name.")
        return

    results = find_student(value)

    if results:
        show_student_card(results[0])
    else:
        messagebox.showerror("Error", "Student not found!")

# removes preset text from entry bar
def clear_placeholder(event):
    if search_entry.get() == "Enter ID or Name":
        search_entry.delete(0, tk.END)
        search_entry.config(fg="light gray")

# adds helpful text in the entry bar before using it
def add_placeholder(event):
    if not search_entry.get():
        search_entry.insert(0, "Enter ID or Name")
        search_entry.config(fg="grey")

# function to display student with highest score
def highest_score():
    students = load_students()
    if students:
        display_students([max(students, key=lambda s: calculate_results(s)[2])])
    else:
        messagebox.showinfo("Information", "No student records found.")

# function to display student with lowest score
def lowest_score():
    students = load_students()
    if students:
        display_students([min(students, key=lambda s: calculate_results(s)[2])])
    else:
        messagebox.showinfo("Information", "No student records found.")

#sort function
def sort_students(choice):
    students = load_students()

    if not students:
        messagebox.showinfo("Information", "No records to sort.")
        return

    reverse = messagebox.askyesno("Sort Order", "Sort in descending order?")

    keys = {
        "Name": lambda s: s["name"].lower(),
        "Student ID": lambda s: s["code"],
        "Percentage": lambda s: calculate_results(s)[2]
    }

    students.sort(key=keys[choice], reverse=reverse)
    display_students(students)

# function for fill student info pop up
def record_form(title, student=None):
    dialog = tk.Toplevel(root)
    dialog.title(title)
    dialog.grab_set()

    fields = ["code", "name", "course", "exam"]
    labels = ["Student ID", "Name", "Course marks (comma-separated)", "Exam score"]
    entries = {}

    for i, key in enumerate(fields):
        default = ""
        if student:
            default = ", ".join(map(str, student[key])) if key == "course" else str(student[key])

        tk.Label(dialog, text=labels[i]).grid(row=i, column=0, padx=10, pady=6)
        entry = tk.Entry(dialog, width=30)
        entry.insert(0, default)
        entry.grid(row=i, column=1, padx=10, pady=6)
        entries[key] = entry

    result = {"values": None}

    def submit():
        result["values"] = {key: entry.get().strip() for key, entry in entries.items()}
        dialog.destroy()

    tk.Button(dialog, text="Save", command=submit).grid(row=4, column=0, pady=10)
    tk.Button(dialog, text="Cancel", command=dialog.destroy).grid(row=4, column=1)

    dialog.wait_window()
    return result["values"]

# function to add student record into the system
def add_student_record():
    values = record_form("Add Student")

    if not values or not all(values.values()):
        return

    try:
        marks = [int(x.strip()) for x in values["course"].split(",")]
        exam = int(values["exam"])
        if not marks or any(x < 0 for x in marks) or exam < 0:
            raise ValueError
    except ValueError:
        messagebox.showerror("Error", "Enter valid non-negative whole numbers.")
        return

    students = load_students()

    if any(s["code"].lower() == values["code"].lower() for s in students):
        messagebox.showerror("Error", "Student ID already exists!")
        return

    students.append({
        "code": values["code"],
        "name": values["name"],
        "course": marks,
        "exam": exam
    })

    save_students(students)
    display_students()
    messagebox.showinfo("Success", "Student added successfully!")

# function to delete student record in the system
def delete_student_record():
    value = simpledialog.askstring("Delete Student", "Enter student ID or name:")
    if not value:
        return

    students = load_students()
    matches = find_student(value)

    if not matches:
        messagebox.showerror("Error", "Student not found!")
    elif len(matches) > 1:
        messagebox.showerror("Error", "More than one student found. Use the student ID.")
    elif messagebox.askyesno("Confirm", "Delete this student record?"):
        students.remove(matches[0])
        save_students(students)
        display_students()
        messagebox.showinfo("Success", "Student deleted successfully!")

# function to edit student record in the system
def update_student_record():
    value = simpledialog.askstring("Update Student", "Enter student ID or name:")
    if not value:
        return

    students = load_students()
    matches = find_student(value)

    if not matches:
        messagebox.showerror("Error", "Student not found!")
        return
    if len(matches) > 1:
        messagebox.showerror("Error", "More than one student found. Use the student ID.")
        return

    student = matches[0]
    values = record_form("Update Student", student)

    if not values or not all(values.values()):
        return

    if any(s != student and s["code"].lower() == values["code"].lower()
           for s in students):
        messagebox.showerror("Error", "Student ID already exists!")
        return

    try:
        marks = [int(x.strip()) for x in values["course"].split(",")]
        exam = int(values["exam"])
        if not marks or any(x < 0 for x in marks) or exam < 0:
            raise ValueError
    except ValueError:
        messagebox.showerror("Error", "Enter valid non-negative whole numbers.")
        return

    student.update({
        "code": values["code"],
        "name": values["name"],
        "course": marks,
        "exam": exam
    })

    save_students(students)
    display_students()
    messagebox.showinfo("Success", "Student updated successfully!")

#function the shows the pop up when double clicking a student
def on_row_double_click(event):
    selected = student_table.identify_row(event.y)
    if selected:
        code = student_table.item(selected, "values")[0]
        matches = find_student(str(code))
        if matches:
            show_student_card(matches[0])

# Main window designs
tk.Label(root, text="S.M.S", font=("Courier New", 22, "bold"),
         bg="#243B55", fg="white", pady=10, anchor="w",
         padx=20).pack(fill="x")

# Buttons and search bar
button_frame = tk.Frame(root)
button_frame.pack(pady=10, fill="x")

tk.Button(button_frame, text="Display All Students",
          command=display_students, width=18).pack(side="left", padx=5)

tk.Button(button_frame, text="Highest Score",
          command=highest_score, width=15).pack(side="left", padx=5)

tk.Button(button_frame, text="Lowest Score",
          command=lowest_score, width=15).pack(side="left", padx=5)

tk.Button(button_frame, text="Search",
          command=search_student, width=10).pack(side="right", padx=5)

search_entry = tk.Entry(button_frame, width=22, font=("Arial", 10), fg="grey")
search_entry.insert(0, "Enter ID or Name")
search_entry.pack(side="right", padx=5)
search_entry.bind("<FocusIn>", clear_placeholder)
search_entry.bind("<FocusOut>", add_placeholder)
search_entry.bind("<Return>", lambda event: search_student())

# Student table
student_table = ttk.Treeview(root, columns=list(columns.keys()), show="headings")

for key, (heading, width) in columns.items():
    student_table.heading(key, text=heading)
    student_table.column(key, width=width)

student_table.pack(fill="both", expand=True, padx=20, pady=15)
student_table.bind("<Double-1>", on_row_double_click)

tk.Label(root, text="Double-click a student row to view their ID card.",
         font=("Arial", 10, "italic")).pack(pady=5)

# Menu bar settings
menu_bar = tk.Menu(root)
main_menu = tk.Menu(menu_bar, tearoff=0)
sort_menu = tk.Menu(main_menu, tearoff=0)

for option in ["Name", "Student ID", "Percentage"]:
    sort_menu.add_command(label=option, command=lambda x=option: sort_students(x))

main_menu.add_cascade(label="Sort Student Records By...", menu=sort_menu)
main_menu.add_command(label="Add a Student Record", command=add_student_record)
main_menu.add_command(label="Delete a Student Record", command=delete_student_record)
main_menu.add_command(label="Update a Student Record", command=update_student_record)

menu_bar.add_cascade(label="Menu", menu=main_menu)
root.config(menu=menu_bar)

display_students()
root.mainloop()
