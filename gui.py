
import tkinter as tk
from tkinter import scrolledtext
import assistant_core

# Main window
root = tk.Tk()
root.title("Mini Alexa - Virtual AI Assistant")
root.geometry("600x500")
root.configure(bg="#172033")

# Heading
title = tk.Label(
    root,
    text="MINI ALEXA",
    font=("Arial", 26, "bold"),
    bg="#172033",
    fg="white"
)
title.pack(pady=20)

# Welcome message
welcome = tk.Label(
    root,
    text="Your Virtual AI Assistant",
    font=("Arial", 14),
    bg="#172033",
    fg="lightblue"
)
welcome.pack()

# Status
status = tk.Label(
    root,
    text="Status: Ready",
    font=("Arial", 12),
    bg="#172033",
    fg="lightgreen"
)
status.pack(pady=15)

# Conversation display
display = scrolledtext.ScrolledText(
    root,
    width=60,
    height=12,
    font=("Arial", 11),
    bg="#26334d",
    fg="white"
)
display.pack(padx=20, pady=10)

display.insert(tk.END, "Mini Alexa is ready!\n")
display.config(state="disabled")


# Connect microphone to assistant
def start_listening():
    mic_button.config(state="disabled")
    status.config(text="Status: Listening...", fg="yellow")
    root.update_idletasks()

    try:
        command = assistant_core.listen()

        if not command:
            response = "I did not hear anything. Please try again."
            assistant_core.speak(response)

        else:
            display.config(state="normal")
            display.insert(tk.END, "You: " + command + "\n")
            display.config(state="disabled")

            response = assistant_core.process_command(command)

            display.config(state="normal")
            display.insert(tk.END, "Mini Alexa: " + response + "\n\n")
            display.config(state="disabled")

    except Exception as error:
        print("Error:", error)
        assistant_core.speak("Something went wrong.")

    status.config(text="Status: Ready", fg="lightgreen")
    mic_button.config(state="normal")


# Microphone button
mic_button = tk.Button(
    root,
    text="🎤 START LISTENING",
    font=("Arial", 13, "bold"),
    bg="#1685d8",
    fg="white",
    command=start_listening
)
mic_button.pack(pady=15)

# Exit button
exit_button = tk.Button(
    root,
    text="EXIT",
    font=("Arial", 11, "bold"),
    bg="#d94343",
    fg="white",
    command=root.destroy
)
exit_button.pack()

root.mainloop()
def welcome_user():
    message = "Welcome! I am Mini Alexa. How can I help you?"
    assistant_core.speak(message)

    display.config(state="normal")
    display.insert(tk.END, "Mini Alexa: " + message + "\n\n")
    display.config(state="disabled")


root.after(500, welcome_user)
