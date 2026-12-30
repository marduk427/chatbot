import tkinter as tk
import random

def get_reply(message):
    message = message.lower()
    if "hello" in message:
        return "Hello there!"
    elif "how are you" in message:
        return "I'm doing great, thanks for asking!"
    elif "lunar" in message:
        return "Lunar! Great choice!"
    elif "pizza" in message and "camping" in message:
        return "Pizza and camping? That's the dream."
    elif "camping" in message:
        return "camping! I love camping!"
    elif "joke" in message:
        return "Why did the wizard bring string to the campsite? To tie up loose ends!"
    elif "bye" in message:
        return "See you later!"
    elif "flip a coin" in message or "coin flip" in message:
        return random.choice(["Heads!", "Tails!"])
    else:
        return random.choice(["That's interesting! Tell me more.", "Really? What else?", "Tell me more about that."])

def send():
    message = entry.get()
    chat.insert(tk.END, "You: " + message + "\n")
    chat.insert(tk.END, "Bot: " + get_reply(message) + "\n")
    entry.delete(0, tk.END)

window = tk.Tk()
window.title("Jerry's Chatbot")

window.configure(bg="darkblue")

chat = tk.Text(window, width=50, height=20, bg="black", fg="white", font=("Arial", 12))
chat.pack()

entry = tk.Entry(window, width=40, font=("Arial", 12))
entry.pack()

button = tk.Button(window, text="Send", command=send, bg="gold", font=("Arial",12))
button.pack()

entry.bind("<Return>", lambda event: send())
window.mainloop()