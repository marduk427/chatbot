import random
import datetime
import random
import datetime
import json
import os

name = ""
if os.path.exists("window_memory.json"):
    with open("window_memory.json", "r") as file:
        name = json.load(file).get("name", "")

def save_name():
    with open("window_memory.json", "w") as file:
        json.dump({"name": name}, file)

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
    elif "magic 8 ball" in message:
        return random.choice(["It is certain", "It is decidedly so", "Without a doubt", "Yes, definitely", "You may rely on it", "As I see it, yes", "Most likely", "Outlook good", "Yes", "Signs point to yes", "Reply hazy, try again", "Ask again later", "Better not tell you now", "Cannot predict now", "Concentrate and ask again", "Don't count on it", "My reply is no", "My sources say no", "Outlook not good", "Very doubtful"])
    elif "camping" in message:
        return "camping! I love camping!"
    elif "joke" in message:
        return "Why did the wizard bring string to the campsite? To tie up loose ends!"
    elif "bye" in message:
        return "See you later!"
    elif "flip a coin" in message or "coin flip" in message:
        return random.choice(["Heads!", "Tails!"])
    elif "roll a die" in message or "dice roll" in message:
        return str(random.randint(1, 6))
    elif "what time" in message:
        now = datetime.datetime.now()
        return "It's " + now.strftime("%I:%M %p")
    elif "what day" in message or "what is the date" in message:
        now = datetime.datetime.now()
        return "Today is " + now.strftime("%A, %B, %d, %Y")
    elif message.startswith("calculate"):
        parts = message.split()
        if len(parts) == 4:
            try:
                first = int(parts[1])
                operator = parts[2]
                second = int(parts[3])
            except ValueError:
                return "Those need to be numbers, like: calculate 5 + 3"
            if operator == "+":
                return f"{first} + {second} = {first + second}"
            elif operator == "-":
                return f"{first} - {second} = {first - second}"
            elif operator == "*":
                return f"{first} * {second} = {first * second}"
            elif operator == "/":
                if second == 0:
                    return "Can't divide by zero!"
                return f"{first} / {second} = {first / second}"
            else:
                return "I only know + - * and /"
        return "Try it like this: calculate 5 + 3"
    elif message.startswith("reverse "):
        text = message [8:]
        return str(text[::-1])
    elif message == "help":
        return "Here's what I can do:\n- Say hello\n- Ask how are you\n- Magic 8 ball [question]\n- Joke\n- Flip a coin\n- Roll a die\n- What time / what day\n- Calculate [number] [operator] [number]\n- Reverse [text]\n- Bye"
    elif "my name is" in message:
        global name
        name = message.split("my name is")[-1].strip()
        save_name()
        return "Nice to meet you, " + name.title() + "!"
    elif "what is my name" in message:
        if name:
            return "Your name is " + name.title()
        return "You haven't told me yet!"
    else:
        return random.choice(["That's interesting! Tell me more.", "Really? What else?", "Tell me more about that."])