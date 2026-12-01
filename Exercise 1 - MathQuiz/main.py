import tkinter as tk
from tkinter import ttk, messagebox
import random
from pathlib import Path
from PIL import Image, ImageTk

class MathQuiz:

    def __init__(self, root):
        self.root = root
        self.root.title("Quick Maffs")

        # logo
        asset_dir = Path(__file__).resolve().parent
        logo_path = asset_dir / "mascot.png"
        logo = Image.open(logo_path).resize((72, 72))
        self.logo = ImageTk.PhotoImage(logo)
        self.root.iconphoto(True, self.logo)

        window_width, window_height = 500, 600
        screen_width = self.root.winfo_screenwidth()
        screen_height = self.root.winfo_screenheight()
        x = (screen_width - window_width) // 2
        y = (screen_height - window_height) // 2
        self.root.geometry(f"{window_width}x{window_height}+{x}+{y}")
        self.root.configure(bg="#F0F8E9")
        self.root.resizable(False, False)

        # =- images -=
        image_path = asset_dir / "home.png"
        image = Image.open(image_path).resize((500, 600))
        self.bg = ImageTk.PhotoImage(image)

        game_image_path = asset_dir / "game.png"
        game_image = Image.open(game_image_path).resize((500, 600))
        self.game_bg = ImageTk.PhotoImage(game_image)

        end_image_path = asset_dir / "END.jpg"
        end_image = Image.open(end_image_path).resize((500, 600))
        self.end_bg = ImageTk.PhotoImage(end_image)

        # =- universal -=
        self.score_tracker = 0
        self.current = 0
        self.active = False
        self.lifelines = 1
        self.duration = None
        self.time = 10

        self.difficulty = {
            "Easy": (1, 9),
            "Medium": (10, 99),
            "Hard": (1000, 9999)
        }

        self.createDesign()
        self.displayMain()

    # =- ui settings -=
    def createDesign(self):

        self.main = tk.Frame(self.root)
        self.game = tk.Frame(self.root)
        self.end = tk.Frame(self.root)

        self.createGame()

        game_background = tk.Label(self.game, image=self.game_bg, borderwidth=0)
        game_background.place(x=0, y=0, relwidth=1, relheight=1)
        game_background.lower()

        end_background = tk.Label(self.end, image=self.end_bg, borderwidth=0)
        end_background.place(x=0, y=0, relwidth=1, relheight=1)
        end_background.lower()

        self.result = tk.Label(
            self.end,
            font=("Arial", 20, "bold"),
            bg="#FAFAFA",
            fg="#397D16"
        )
        self.result.pack(pady=(150, 40 ))

        tk.Button(
            self.end,
            text="PLAY AGAIN",
            font=("Arial", 12, "bold"),
            width=18,
            height=2,
            bg="#58CC02",
            fg="white",
            relief="flat",
            cursor="hand2",
            command=self.displayMain
        ).pack(pady=10)

        tk.Button(
            self.end,
            text="EXIT",
            font=("Arial", 12, "bold"),
            width=18,
            height=2,
            bg="#FF4B4B",
            fg="white",
            relief="flat",
            cursor="hand2",
            command=self.root.destroy
        ).pack(pady=10)
        
    # =- game interactives and widgets -=
    def createGame(self):

        self.counter = tk.Label(
            self.game,
            font=("Helvetica", 14, "bold"),
            bg="#FAF5EE",
            fg="#2B2C2A"
        )
        self.counter.place(x=50 ,y=350)

        self.bar = ttk.Progressbar(
            self.game,
            length=260,
            maximum=10,
        )
        self.bar.place(x=30, y=300)

        self.timer_label = tk.Label(
            self.game,
            font=("Helvetica", 12, "bold"),
            bg="#F0F8E9",
            fg="#397D16"
        )
        self.timer_label.place(x=300, y=300)

        self.question = tk.Label(
            self.game,
            font=("Helvetica", 30, "bold"),
            bg="#FFFFFF",
            fg="#397D16"
        )
        self.question.place(x=90, y=100)

        self.entry = tk.Entry(
            self.game,
            font=("Helvetica", 24),
            justify="center",
            width=15
        )
        self.entry.place(x=120, y=390)
        self.entry.bind("<Return>", lambda _event: self.isCorrect())

        self.feedback = tk.Label(
            self.game,
            font=("Arial", 12, "bold"),
            bg="#FFFFFF",
            fg="#58A700"
        )
        self.feedback.place(x= 120, y=160)

        tk.Button(
            self.game,
            text="SUBMIT ANSWER",
            font=("Arial", 12, "bold"),
            width=18,
            height=2,
            bg="#58CC02",
            fg="white",
            relief="flat",
            cursor="hand2",
            command=self.isCorrect
        ).place(x=150, y=450)

    # =- Home Screen -=
    def displayMain(self):
        self.stopTimer()
        self.active = False

        self.game.pack_forget()
        self.end.pack_forget()
        self.main.pack(fill="both", expand=True)

        for widget in self.main.winfo_children():
            widget.destroy()

        self.main.configure(bg="#F0F8E9")

        background = tk.Label(self.main, image=self.bg, borderwidth=0)
        background.place(x=0, y=0, relwidth=1, relheight=1)

        # text bubble 
        tk.Label(
            self.main,
            text="Hey! Wanna test yourself?",
            font=("Arial", 18, "bold"),
            bg="#FFFFFF",
            fg="#527D3C"
        ).place(x=70, y=140)

        tk.Label(
            self.main,
            text="Try out your Math Skill(z) with us!",
            font=("Arial", 11),
            bg="#FFFFFF",
            fg="#527D3C"
        ).place(x=100, y=180)

        tk.Label(
            self.main,
            text="Choose one of the difficulties below:",
            font=("Arial", 11),
            bg="#FFFFFF",
            fg="#527D3C"
        ).place(x=100, y=210)

        # difficulty button properties
        colours = ["#58CC02", "#F6901C", "#FF5500"]

        number = 1

        for level in self.difficulty:
            tk.Button(
                self.main,
                text=level.upper(),
                font=("Arial", 13, "bold"),
                width=26,
                height=1,
                bg=colours[number - 1],
                fg="white",
                activebackground=colours[number - 1],
                activeforeground="white",
                relief="raised",
                bd=3,
                cursor="hand2",
                command=lambda l=level: self.startQuiz(l)
            ).place(x=40, y=420 + ((number - 1) * 50))

            number += 1

    # random number generation
    def randomInt(self):
        return random.randint(self.minimum, self.maximum)

    # random operation generation
    def decideOperation(self):
        return random.choice(["+", "-"])

    # =- Displays Questions -=
    def displayQuestion(self):
        num1 = self.randomInt()
        num2 = self.randomInt()
        operation = self.decideOperation()

        if operation == "+":
            self.correct = num1 + num2
        else:
            self.correct = num1 - num2

        question_font = 19 if self.maximum >= 1000 else 30
        self.question.config(
            text=f"{num1} {operation} {num2} = ?",
            font=("Helvetica", question_font, "bold")
        )

        self.entry.delete(0, tk.END)
        self.entry.focus()

        self.feedback.config(text="")

        self.lifelines = 1
        self.active = True
        self.startTimer()

    # checks answer's validity
    def isCorrect(self):
        if not self.active:
            return

        try:
            entry = int(self.entry.get())

        except ValueError:
            messagebox.showerror(
                "Nope!",
                "That's not a valid number!"
            )
            self.entry.delete(0, tk.END)
            self.entry.focus()
            return

        if entry == self.correct:
            self.active = False
            self.stopTimer()

            if self.lifelines == 1:
                self.score_tracker += 10
                points = 10
            else:
                self.score_tracker += 5
                points = 5

            self.feedback.config(
                text=f"+{points} POINTS!",
                fg="#58A700"
            )

            self.root.after(300, self.nextQuestion)

        else:
            if self.lifelines == 1:
                self.lifelines = 2
                self.stopTimer()

                messagebox.showwarning(
                    "Incorrect!",
                    "Try again!"
                )

                self.entry.delete(0, tk.END)
                self.entry.focus()
                self.updateTimer()

            else:
                self.active = False
                self.stopTimer()

                messagebox.showerror(
                    "Incorrect!",
                    f"The answer was {self.correct}."
                )

                self.root.after(300, self.nextQuestion)

    # results for end
    def displayResults(self):
        self.stopTimer()
        self.active = False
        self.game.pack_forget()

        if self.score_tracker > 90:
            grade = "A+"
        elif self.score_tracker >= 80:
            grade = "A"
        elif self.score_tracker >= 70:
            grade = "B"
        elif self.score_tracker >= 60:
            grade = "C"
        elif self.score_tracker >= 50:
            grade = "D"
        else:
            grade = "F"

        self.result.config(
            text=f"Final Score: {self.score_tracker}/100\n"
                 f"Grade: {grade}"
        )

        self.end.pack(fill="both", expand=True)

    # starts quiz
    def startQuiz(self, level):
        self.minimum, self.maximum = self.difficulty[level]

        self.score_tracker = 0
        self.current = 0

        self.main.pack_forget()
        self.game.pack(fill="both", expand=True)

        self.nextQuestion()

    # keeps track of current and next question
    def nextQuestion(self):
        self.stopTimer()

        if self.current == 10:
            self.displayResults()

        else:
            self.current += 1

            self.counter.config(
                text=f"QUESTION {self.current} OF 10"
            )

            self.displayQuestion()

    # =- countdown timer settings -=
    def startTimer(self):
        self.time = 10
        self.updateTimer()

    def updateTimer(self):
        if not self.active:
            return

        self.bar["value"] = self.time
        self.timer_label.config(text=f"{self.time} s")

        if self.time == 0:
            self.active = False
            self.duration = None

            messagebox.showwarning(
                "Time's Up!",
                f"You're out of time!\n"
                f"The answer was {self.correct}."
            )

            self.nextQuestion()

        else:
            self.time -= 1
            self.duration = self.root.after(
                1000, self.updateTimer
            )

    # stops timer
    def stopTimer(self):
        if self.duration is not None:
            self.root.after_cancel(self.duration)
            self.duration = None


root = tk.Tk()
app = MathQuiz(root)
root.mainloop()
