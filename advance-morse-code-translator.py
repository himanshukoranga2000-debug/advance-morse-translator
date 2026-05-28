# =========================================================
# IMPORTS
# =========================================================

import tkinter as tk                    # For GUI
from tkinter import messagebox          # For showing warning messages pop up window
import winsound                         # winsound.Beep(frequency, duration)
import threading                        # For running multiple tasks otherwise GUI freez in producing sound
import time                             # Use for performin multiple task at a time like producing sound and highlighting text at the same time
import pyttsx3                          # For text to speech (pip install pyttsx3)

# =========================================================
# WINDOW
# =========================================================

root = tk.Tk()

root.title("Advanced Morse & Braille Interpretation System")

root.geometry("1100x1000")

root.configure(bg="#112147")

root.resizable(True, True)                  # Allow window resizing(User can resize window)

# =========================================================
#||                     FADE IN EFFECT                   ||
# =========================================================

root.attributes("-alpha", 0.0)

for i in range(101):

    root.attributes("-alpha", i / 100)              # attribute = changes special window properties
                                                    # "-alpha" = controls window transparency (0.0 = fully transparent, 1.0 = fully opaque)
    root.update()

    time.sleep(0.01)

# =========================================================
# VARIABLES                                              # ctrl the translation morse to word and vice versa
# =========================================================

is_reversed = False

engine = pyttsx3.init()             # Speech engene

engine.setProperty("rate", 120)     # ctrl speeking speed

# =========================================================
# MORSE DICTIONARY
# =========================================================

morse_code = {                          # Morse code mapping for letters, digits, and space
 "A": ".-", "B": "-...", "C": "-.-.",
    "D": "-..", "E": ".", "F": "..-.",
    "G": "--.", "H": "....", "I": "..",
    "J": ".---", "K": "-.-", "L": ".-..",
    "M": "--", "N": "-.", "O": "---",
    "P": ".--.", "Q": "--.-", "R": ".-.",
    "S": "...", "T": "-", "U": "..-",
    "V": "...-", "W": ".--", "X": "-..-",
    "Y": "-.--", "Z": "--..",

    "0": "-----", "1": ".----", "2": "..---",
    "3": "...--", "4": "....-", "5": ".....",
    "6": "-....", "7": "--...", "8": "---..",
    "9": "----.",

    " ": "/"
}

reverse_morse = {                          # Reverse mapping for Morse code to letters, digits, and space   

    value: key for key, value in morse_code.items()

}

# =========================================================
# PLACEHOLDER FUNCTIONS
# =========================================================

def clear_placeholder(event, box, placeholder):

    if box.get("1.0", "end-1c") == placeholder:

        box.delete("1.0", tk.END)

        box.config(fg="white")


def add_placeholder(event, box, placeholder):

    if box.get("1.0", "end-1c") == "":

        box.insert("1.0", placeholder)

        box.config(fg="gray") 

# =========================================================
# BUTTON HOVER
# =========================================================

def hover_on(event):

    event.widget.config(bg="#38bdf8")


def hover_off(event):

    text = event.widget.cget("text")

    if text == "TRANSLATE":

        event.widget.config(bg="#00FFFF")

    elif text == "PLAY SOUND":

        event.widget.config(bg="#22c55e")

    elif text == "CLEAR":

        event.widget.config(bg="#ef4444")

    else:

        event.widget.config(bg="#2563eb")

# =========================================================
# TYPING EFFECT
# =========================================================

def type_effect(text):              #H
                                    #HE
                                    #HEL
                                    #HELL
                                    #HELLO

    box2.delete("1.0", tk.END)

    for char in text:

        box2.insert(tk.END, char)

        box2.update()

        time.sleep(0.015)

# =========================================================
# SWAP FUNCTION
# =========================================================

def swap_boxes():

    global is_reversed

    text1 = box1.get("1.0", tk.END).strip()

    text2 = box2.get("1.0", tk.END).strip()

    box1.delete("1.0", tk.END)

    box2.delete("1.0", tk.END)

    box1.insert("1.0", text2)

    box2.insert("1.0", text1)

    if not is_reversed:

        box1_label.config(text="Type Morse Code")

        box2_label.config(text="Translated Text")

    else:

        box1_label.config(text="Type Something")

        box2_label.config(text="Translate in Morse Code")

    is_reversed = not is_reversed

# =========================================================
# TRANSLATE FUNCTION
# =========================================================

def translate():

    text = box1.get("1.0", tk.END).strip()

    if text == "" or text == "Type something...":

        messagebox.showwarning(
            "Warning",
            "Please enter some text"
        )

        return

    result = ""

    # =====================================================
    # TEXT → MORSE
    # =====================================================

    if not is_reversed:

        text = text.upper()

        for char in text:

            result += morse_code.get(char, "?") + " "

        result = result.strip()

    # =====================================================
    # MORSE → TEXT
    # =====================================================

    else:

        codes = text.split()

        for code in codes:

            result += reverse_morse.get(code, "?")

    type_effect(result)

    box2.config(fg="white")

# =========================================================
# PERFECT SYNCHRONIZED SOUND
# =========================================================

def play_sound():

    DOT = 150
    DASH = 450

    SYMBOL_PAUSE = 0.15
    LETTER_PAUSE = 0.3
    WORD_PAUSE = 0.7

    # =====================================================
    # TEXT → MORSE SOUND
    # =====================================================

    if not is_reversed:

        morse_text = box2.get("1.0", tk.END).strip()

        if morse_text == "":
            return

        for i, symbol in enumerate(morse_text):

            # Remove old highlight
            box2.tag_remove("highlight", "1.0", tk.END)

            # Current symbol position
            start = f"1.{i}"
            end = f"1.{i+1}"

            # Highlight current symbol
            box2.tag_add("highlight", start, end)

            box2.tag_config(
                "highlight",
                background="#00FFFF",
                foreground="black"
            )

            # Turn signal ON
            signal_canvas.itemconfig(
                signal_light,
                fill="#00FF00"
            )

            root.update()

            # =================================================
            # DOT
            # =================================================

            if symbol == ".":

                winsound.Beep(1000, DOT)

            # =================================================
            # DASH
            # =================================================

            elif symbol == "-":

                winsound.Beep(1000, DASH)

            # =================================================
            # LETTER SPACE
            # =================================================

            elif symbol == " ":

                signal_canvas.itemconfig(
                    signal_light,
                    fill="#1e293b"
                )

                root.update()

                time.sleep(LETTER_PAUSE)

                continue

            # =================================================
            # WORD SPACE
            # =================================================

            elif symbol == "/":

                signal_canvas.itemconfig(
                    signal_light,
                    fill="#1e293b"
                )

                root.update()

                time.sleep(WORD_PAUSE)

                continue

            # Turn signal OFF
            signal_canvas.itemconfig(
                signal_light,
                fill="#1e293b"
            )

            root.update()

            # Pause between symbols
            time.sleep(SYMBOL_PAUSE)

        # Remove highlight
        box2.tag_remove("highlight", "1.0", tk.END)

    # =====================================================
    # MORSE → TEXT SPEECH
    # =====================================================

    else:

        translated_text = box2.get("1.0", tk.END).strip()

        if translated_text == "":
            return

        # Speak FULL sentence
        engine.say(translated_text)

        # Speech thread
        speech_thread = threading.Thread(
            target=engine.runAndWait
        )

        speech_thread.start()

        # Highlight while speaking
        for i, char in enumerate(translated_text):

            box2.tag_remove("highlight", "1.0", tk.END)

            start = f"1.{i}"
            end = f"1.{i+1}"

            box2.tag_add("highlight", start, end)

            box2.tag_config(
                "highlight",
                background="#00FFFF",
                foreground="black"
            )

            root.update()

            if char == " ":

                time.sleep(0.15)

            else:

                time.sleep(0.08)

        speech_thread.join()

        box2.tag_remove("highlight", "1.0", tk.END)

# =========================================================
# THREADING
# =========================================================

def sound_thread():

    threading.Thread(
        target=play_sound,
        daemon=True
    ).start()

# =========================================================
# CLEAR FUNCTION
# =========================================================

def clear_all():

    box1.delete("1.0", tk.END)

    box2.delete("1.0", tk.END)

# =========================================================
# TITLE ANIMATION
# =========================================================

colors = [

    "#00FFFF",
    "#38bdf8",
    "#FFFFFF"

]

color_index = 0

def animate_title():

    global color_index

    title.config(fg=colors[color_index])

    color_index = (color_index + 1) % len(colors)

    root.after(500, animate_title)

# =========================================================
# TITLE
# =========================================================

title = tk.Label(

    root,

    text="Smart Morse Code Translator",

    font=("Helvetica", 30, "bold"),

    fg="#00FFFF",

    bg="#0f172a"
)

title.pack(pady=20)

animate_title()

# =========================================================
# SIGNAL LIGHT
# =========================================================

signal_canvas = tk.Canvas(

    root,

    width=80,

    height=80,

    bg="#0f172a",

    highlightthickness=0
)

signal_canvas.pack()

signal_light = signal_canvas.create_oval(

    20,
    20,
    60,
    60,

    fill="#1e293b"
)

# =========================================================
# MAIN FRAME
# =========================================================

main_frame = tk.Frame(

    root,

    bg="#0f172a"
)

main_frame.pack(pady=30)

# =========================================================
# BOX 1
# =========================================================

box1_label = tk.Label(

    main_frame,

    text="Type Something",

    font=("Arial", 16, "bold"),

    fg="white",

    bg="#0f172a"
)

box1_label.grid(row=0, column=0, pady=10)

box1 = tk.Text(

    main_frame,

    height=12,

    width=35,

    font=("Times New Roman", 14),

    bg="#1e293b",

    fg="gray",

    insertbackground="white",

    relief="flat",

    padx=15,

    pady=15
)

box1.grid(row=1, column=0, padx=20)

box1.insert("1.0", "Type something...")

box1.bind(
    "<FocusIn>",
    lambda event: clear_placeholder(
        event,
        box1,
        "Type something..."
    )
)

box1.bind(
    "<FocusOut>",
    lambda event: add_placeholder(
        event,
        box1,
        "Type something..."
    )
)

# =========================================================
# SWAP BUTTON
# =========================================================

swap_btn = tk.Button(

    main_frame,

    text="⇄",

    font=("Times New Roman", 24, "bold"),

    command=swap_boxes,

    bg="#2563eb",

    fg="white",

    width=3,

    relief="flat",

    cursor="hand2"
)

swap_btn.grid(row=1, column=1, padx=15)

swap_btn.bind("<Enter>", hover_on)

swap_btn.bind("<Leave>", hover_off)

# =========================================================
# BOX 2
# =========================================================

box2_label = tk.Label(

    main_frame,

    text="Translate in Morse Code",

    font=("Times New Roman", 16, "bold"),

    fg="white",

    bg="#0f172a"
)

box2_label.grid(row=0, column=2, pady=10)

box2 = tk.Text(

    main_frame,

    height=12,

    width=35,

    font=("Times New Roman", 14),

    bg="#1e293b",

    fg="gray",

    insertbackground="white",

    relief="flat",

    padx=15,

    pady=15
)

box2.grid(row=1, column=2, padx=20)

box2.insert("1.0", "Translate in Morse Code...")

box2.bind(
    "<FocusIn>",
    lambda event: clear_placeholder(
        event,
        box2,
        "Translate in Morse Code..."
    )
)

box2.bind(
    "<FocusOut>",
    lambda event: add_placeholder(
        event,
        box2,
        "Translate in Morse Code..."
    )
)

# =========================================================
# BUTTON FRAME
# =========================================================

button_frame = tk.Frame(

    root,

    bg="#0f172a"
)

button_frame.pack(pady=20)

# =========================================================
# TRANSLATE BUTTON
# =========================================================

translate_btn = tk.Button(

    button_frame,

    text="TRANSLATE",

    command=translate,

    font=("Times New Roman", 14, "bold"),

    bg="#00FFFF",

    fg="black",

    padx=20,

    pady=10,

    relief="flat",

    cursor="hand2"
)

translate_btn.grid(row=0, column=0, padx=15)

translate_btn.bind("<Enter>", hover_on)

translate_btn.bind("<Leave>", hover_off)

# =========================================================
# PLAY SOUND BUTTON
# =========================================================

sound_btn = tk.Button(

    button_frame,

    text="PLAY SOUND",

    command=sound_thread,

    font=("Times New Roman", 14, "bold"),

    bg="#22c55e",

    fg="white",

    padx=20,

    pady=10,

    relief="flat",

    cursor="hand2"
)

sound_btn.grid(row=0, column=1, padx=15)

sound_btn.bind("<Enter>", hover_on)

sound_btn.bind("<Leave>", hover_off)

# =========================================================
# CLEAR BUTTON
# =========================================================

clear_btn = tk.Button(

    button_frame,

    text="CLEAR",

    command=clear_all,

    font=("Times New Roman", 14, "bold"),

    bg="#ef4444",

    fg="white",

    padx=20,

    pady=10,

    relief="flat",

    cursor="hand2"
)

clear_btn.grid(row=0, column=2, padx=15)

clear_btn.bind("<Enter>", hover_on)

clear_btn.bind("<Leave>", hover_off)

# =========================================================
# FOOTER
# =========================================================

footer = tk.Label(

    root,

    text="Developed By Himanshu",

    font=("Times New Roman", 11),

    fg="gray",

    bg="#0f172a"
)

footer.pack(side="bottom", pady=15)

# =========================================================
# RUN APP
# =========================================================

root.mainloop()