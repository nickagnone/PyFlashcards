import json
import random
import tkinter as tk

# Load flashcards from JSON
with open("flashcards.json", "r") as file:
    flashcard_data = json.load(file)

# Shuffle flashcards
random.shuffle(flashcard_data)

# Initialize Tkinter
root = tk.Tk()
root.title("PyCardQuiz")
root.geometry("600x300")
root.resizable(False, False)

# Current flashcard index
current_index = 0
showing_answer = False

# Labels
question_label = tk.Label(root, text="", wraplength=550, font=("Arial", 16), justify="center")
question_label.pack(pady=40)

# Button callback
def button_click():
    global current_index, showing_answer
    if not showing_answer:
        # Show answer
        question_label.config(text=flashcard_data[current_index]["answer"])
        flashcard_button.config(text="Next Question")
        showing_answer = True
    else:
        # Move to next flashcard
        current_index = (current_index + 1) % len(flashcard_data)
        question_label.config(text=flashcard_data[current_index]["question"])
        flashcard_button.config(text="Show Answer")
        showing_answer = False

# Button
flashcard_button = tk.Button(root, text="Show Answer", command=button_click, font=("Arial", 14))
flashcard_button.pack(pady=20)

# Show first question
question_label.config(text=flashcard_data[current_index]["question"])

# Run the GUI
root.mainloop()
