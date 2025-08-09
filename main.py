from tkinter import *
import pandas as pd
import random
import os

# Constants
BACKGROUND_COLOR = "#B1DDC6"
TIMER_DURATION = 5  # Default duration for countdown (can be adjusted)
CSV_PATH = os.path.join("Flashy-main", "data", "words_to_learn.csv")

# Load Data with Error Handling
try:
    df = pd.read_csv(CSV_PATH)
except FileNotFoundError:
    df = pd.DataFrame(columns=["Japanese", "English"])
except pd.errors.EmptyDataError:
    print("File is empty or corrupted")
    df = pd.DataFrame(columns=["Japanese", "English"])

# Get a random word
random_row = df.sample(n=1)
japanese_word = random_row["Japanese"].values[0]
english_word = random_row["English"].values[0]

# Initialize the timer variable
timer = None


# ---------------------------- Wrong Button Mechanism ------------------------------- #
def next_word():
    global japanese_word, english_word, random_row, timer

    # Stop any ongoing timer before starting a new one
    if timer:
        window.after_cancel(timer)

    random_row = df.sample(n=1)
    japanese_word = random_row["Japanese"].values[0]
    english_word = random_row["English"].values[0]
    canvas.itemconfig(title_text, text="Japanese", fill='black')
    canvas.itemconfig(word_text, text=japanese_word, fill='black')
    canvas.itemconfig(images, image=front_image)

    count_down(TIMER_DURATION)


# ---------------------------- Right Button Mechanism ------------------------------- #
def right_answer():
    global df
    word_to_delete = japanese_word

    # Drop the word from the dataframe
    df = df[df["Japanese"] != word_to_delete]
    # Save only when the app closes or use a button for saving explicitly
    # You could also save periodically if needed
    df.to_csv(CSV_PATH, index=False)

    # Get the next word
    next_word()


# ---------------------------- Card Flip Mechanism ------------------------------- #
def flip_card():
    if canvas.itemcget(title_text, "text") == "Japanese":
        canvas.itemconfig(title_text, text="English", fill='white')
        canvas.itemconfig(word_text, text=english_word, fill='white')
        canvas.itemconfig(images, image=back_image)
    else:
        canvas.itemconfig(title_text, text="Japanese", fill='black')
        canvas.itemconfig(word_text, text=japanese_word, fill='black')
        canvas.itemconfig(images, image=front_image)


# ---------------------------- Countdown Mechanism ------------------------------- #
def count_down(count):
    global timer
    canvas.itemconfig(timer_text, text=f"{count}")

    if count > 0:
        timer = window.after(1000, count_down, count - 1)
    else:
        canvas.itemconfig(title_text, text="English", fill='white')
        canvas.itemconfig(word_text, text=english_word, fill='white')
        canvas.itemconfig(images, image=back_image)
        canvas.itemconfig(timer_text, text="")  # Clear the timer


# ---------------------------- UI Setup ------------------------------- #
window = Tk()
window.title("Flashy")
window.config(padx=20, pady=20, bg=BACKGROUND_COLOR)

# Canvas setup
canvas = Canvas(width=800, height=526, bg=BACKGROUND_COLOR, highlightthickness=0)
front_image = PhotoImage(file="./Flashy-main/images/card_front.png")
back_image = PhotoImage(file="./Flashy-main/images/card_back.png")
images = canvas.create_image(400, 263, image=front_image)
title_text = canvas.create_text(400, 95, text="Japanese", fill="black", font=("Arial", 30, "normal"))
timer_text = canvas.create_text(700, 70, text="", fill="black", font=("Arial", 30, "normal"))
word_text = canvas.create_text(400, 200, text=japanese_word, fill="black", font=("Arial", 35, "bold"))
canvas.grid(column=0, row=0, columnspan=3)

# Buttons
right_image = PhotoImage(file="./Flashy-main/images/right.png")
right_button = Button(image=right_image, highlightthickness=0, command=right_answer)
right_button.grid(column=0, row=1)

flip_button = Button(text="Flip", highlightthickness=0, font=("Arial", 30, "bold"), command=flip_card)
flip_button.grid(column=1, row=1)

wrong_image = PhotoImage(file="./Flashy-main/images/wrong.png")
wrong_button = Button(image=wrong_image, highlightthickness=0, command=next_word)
wrong_button.grid(column=2, row=1)

# Start initial countdown
count_down(TIMER_DURATION)

# Main loop
window.mainloop()
