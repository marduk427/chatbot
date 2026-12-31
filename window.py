import tkinter as tk
from brain import get_reply

def send():
    message = entry.get()
    chat.config(state="normal")
    chat.insert(tk.END, "You: " + message + "\n")
    bot_reply = get_reply(message)
    chat.insert(tk.END, "Bot: " + bot_reply + "\n")
    chat.config(state="disabled")
    entry.delete(0, tk.END)
    chat.see(tk.END)
def clear_chat():
    chat.config(state="normal")
    chat.delete("1.0", tk.END)
    chat.config(state="disabled")

window = tk.Tk()
window.title("Jerry's Chatbot")
window.configure(bg="darkblue")

chat_frame = tk.Frame(window, bg="darkblue")
chat_frame.pack()

scrollbar = tk.Scrollbar(chat_frame)
scrollbar.pack(side="right", fill="y")


chat = tk.Text(chat_frame, width=50, height=20, bg="black", fg="white", font=("Arial", 12), state="disabled", yscrollcommand=scrollbar.set)
chat.pack(side="left")

scrollbar.config(command=chat.yview)

entry = tk.Entry(window, width=40, font=("Arial", 12))
entry.pack()
entry.focus()

button_frame = tk.Frame(window, bg="darkblue")
button_frame.pack()

button = tk.Button(button_frame, text="Send", command=send, bg="gold", font=("Arial", 12))
button.pack(side="left", padx=5)

clear_button = tk.Button(button_frame, text="Clear", command=clear_chat, bg="red", font=("Arial", 12))
clear_button.pack(side="left", padx=5)

entry.bind("<Return>", lambda event: send())
window.mainloop()