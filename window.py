import random
import json
import os
import tkinter as tk
from tkinter import messagebox
import datetime
from brain import get_reply
from brain import name

history = []
history_index = 0
font_size = 12
dark = True
typing = False

if os.path.exists("settings.json"):
    with open("settings.json", "r") as file:
        settings = json.load(file)
    font_size = settings.get("font_size", 12)
    dark = settings.get("dark", True)

def save_settings():
    with open("settings.json", "w") as file:
        json.dump({"font_size": font_size, "dark": dark}, file)

def send():
    global history, history_index, typing
    message = entry.get()
    if not message.strip():
        return
    history.append(message)
    typing = True
    history_index = len(history)
    chat.config(state="normal")
    now = datetime.datetime.now().strftime("%I:%M %p")
    date = datetime.datetime.now().strftime("%Y-%m-%d")
    chat.insert(tk.END, "[" + date + " " + now + "] ", "time")
    chat.insert(tk.END, "You: ", "you")
    chat.insert(tk.END, message + "\n")
    chat.config(state="disabled")
    entry.delete(0, tk.END)
    chat.see(tk.END)
    window.after(random.randint(400, 1200), lambda: show_reply(message))
    status.config(text="Bot is typing...")

def get_greeting():
    if name:
        return "Welcome back, " + name.title() + "! Type 'help' to see what I can do."
    return "Hello! Type 'help' to see what I can do."

def clear_chat():
    chat.config(state="normal")
    chat.delete("1.0", tk.END)
    chat.config(state="disabled")

def save_chat():
    text = chat.get("1.0", tk.END)
    with open("chat_log.txt", "w") as file:
        file.write(text)

def recall(event):
    global history_index
    if not history:
        return
    if event.keysym == "Up":
        if history_index > 0:
            history_index -= 1
        entry.delete(0, tk.END)
        entry.insert(0, history[history_index])
    elif event.keysym == "Down":
        if history_index < len(history) - 1:
            history_index += 1
            entry.delete(0, tk.END)
            entry.insert(0, history[history_index])
        else:
            history_index = len(history)
            entry.delete(0, tk.END)

def show_reply(message):
    global typing
    typing = False
    chat.config(state="normal")
    now = datetime.datetime.now().strftime("%I:%M %p")
    date = datetime.datetime.now().strftime("%Y-%m-%d")
    chat.insert(tk.END, "[" + date + " " + now + "] ", "time")
    chat.insert(tk.END, "Bot: ", "bot")
    chat.insert(tk.END, get_reply(message) + "\n")
    chat.config(state="disabled")
    chat.see(tk.END)
    status.config(text="Ready")

def on_close():
    save_chat()
    window.destroy()

def bigger_font():
    global font_size
    if font_size < 24:
        font_size += 1
        chat.config(font=("Arial", font_size))
        entry.config(font=("Arial", font_size))
        save_settings()

def smaller_font():
    global font_size
    if font_size > 8:
        font_size -= 1
        chat.config(font=("Arial", font_size))
        entry.config(font=("Arial", font_size))
        save_settings()

def toggle_theme():
    global dark
    dark = not dark
    if dark:
        window.configure(bg="darkblue")
        chat.config(bg="black", fg="white")
        button_frame.configure(bg="darkblue")
        status.config(bg="darkblue", fg="white")
        chat_frame.configure(bg="darkblue")
    else:
        window.configure(bg="lightgray")
        chat.config(bg="white", fg="black")
        button_frame.configure(bg="lightgray")
        status.config(bg="lightgray", fg="black")
        chat_frame.configure(bg="lightgray")
    save_settings()

def tick():
    now = datetime.datetime.now().strftime("%I:%M:%S %p")
    if typing:
        status.config(text="Bot is typing... " + now)
    else:
        status.config(text="Ready - " + now)
    window.after(1000, tick)

window = tk.Tk()
window.title("Jerry's Chatbot")
window.geometry("520x480")
window.configure(bg="darkblue")

chat_frame = tk.Frame(window, bg="darkblue")
chat_frame.pack(fill="both", expand=True)

scrollbar = tk.Scrollbar(chat_frame)
scrollbar.pack(side="right", fill="y")

chat = tk.Text(chat_frame, width=50, height=20, bg="black", fg="white", font=("Arial", font_size), state="disabled", yscrollcommand=scrollbar.set, wrap="word")
chat.pack(side="left", fill="both", expand=True)

scrollbar.config(command=chat.yview)

old = ""
if os.path.exists("chat_log.txt"):
    with open("chat_log.txt", "r") as file:
        old = file.read()
if old.strip():
    chat.config(state="normal")
    chat.insert(tk.END, old)
    chat.config(state="disabled")
else:
    chat.config(state="normal")
    chat.insert(tk.END, "Bot: " + get_greeting() + "\n")
    chat.config(state="disabled")
chat.see(tk.END)

entry = tk.Entry(window, width=40, font=("Arial", font_size))
entry.pack(fill="x", padx=5)
entry.focus()

button_frame = tk.Frame(window, bg="darkblue")
button_frame.pack()

menu_bar = tk.Menu(window)
file_menu = tk.Menu(menu_bar, tearoff=0)
file_menu.add_command(label="Save Chat", command=save_chat)
file_menu.add_command(label="Clear Chat", command=clear_chat)
file_menu.add_separator()
file_menu.add_command(label="Exit", command=on_close)
menu_bar.add_cascade(label="File", menu=file_menu)
help_menu = tk.Menu(menu_bar, tearoff=0)
help_menu.add_command(label="Help", command=lambda: show_reply("help"))
menu_bar.add_cascade(label="Help", menu=help_menu)
about_menu = tk.Menu(menu_bar, tearoff=0)
about_menu.add_command(label="About", command=lambda: messagebox.showinfo("About", "Jerry's Chatbot\nVersion 1.0\nCreated by Jerry"))
menu_bar.add_cascade(label="About", menu=about_menu)
window.config(menu=menu_bar)

button = tk.Button(button_frame, text="Send", command=send, bg="gold", font=("Arial", 12))
button.pack(side="left", padx=5)

clear_button = tk.Button(button_frame, text="Clear", command=clear_chat, bg="red", font=("Arial", 12))
clear_button.pack(side="left", padx=5)

save_button = tk.Button(button_frame, text="Save", command=save_chat, bg="green", font=("Arial", 12))
save_button.pack(side="left", padx=5)

bigger_button = tk.Button(button_frame, text="A+", command=bigger_font, bg="gold", font=("Arial", 12))
bigger_button.pack(side="left", padx=5)

smaller_button = tk.Button(button_frame, text="A-", command=smaller_font, bg="gold", font=("Arial", 12))
smaller_button.pack(side="left", padx=5)

theme_button = tk.Button(button_frame, text="Theme", command=toggle_theme, bg="cyan", font=("Arial", 12))
theme_button.pack(side="left", padx=5)

chat.tag_config("you", foreground="gold")
chat.tag_config("bot", foreground="lightblue")
chat.tag_config("time", foreground="gray")

entry.bind("<Return>", lambda event: send())
entry.bind("<Up>", recall)
entry.bind("<Down>", recall)

status = tk.Label(window, text="Ready", bg="darkblue", fg="white", anchor="w")
status.pack(fill="x")

if not dark:
    window.configure(bg="lightgray")
    chat.config(bg="white", fg="black")
    button_frame.configure(bg="lightgray")
    status.config(bg="lightgray", fg="black")
    chat_frame.configure(bg="lightgray")
window.protocol("WM_DELETE_WINDOW", on_close)
tick()
window.mainloop()