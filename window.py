import tkinter as tk
from brain import get_reply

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