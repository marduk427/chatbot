import random
import datetime
import json
import os
import requests

name = ""
favorite_game = ""
favorite_food = ""
favorite_campground = ""
learned = {}
todos = []
wins = 0
losses = 0
secret_number = 0
guesses = 0

if os.path.exists("window_memory.json"):
    with open("window_memory.json", "r") as file:
        memory = json.load(file)
    name = memory.get("name", "")
    favorite_game = memory.get("favorite_game", "")
    favorite_food = memory.get("favorite_food", "")
    favorite_campground = memory.get("favorite_campground", "")
    wins = memory.get("wins", 0)
    losses = memory.get("losses", 0)
    learned = memory.get("learned", {})
    todos = memory.get("todos",[])

def save_memory():
    with open("window_memory.json", "w") as file:
        json.dump({"name": name, "favorite_game": favorite_game, "favorite_food": favorite_food, "favorite_campground": favorite_campground, "wins": wins, "losses": losses,"learned": learned, "todos": todos}, file)

def fahrenheit_to_celsius(fahrenheit):
    return (fahrenheit - 32) * 5 / 9

def celsius_to_fahrenheit(celsius):
    return celsius * 9 / 5 + 32

def factorial(number):
    if number <= 1:
        return 1
    return number * factorial(number - 1)

def fibonacci(number):
    if number == 0:
        return 0
    elif number == 1:
        return 1
    return fibonacci(number - 1) + fibonacci(number - 2)

def get_reply(message):
    global name, favorite_game, favorite_food, favorite_campground, wins, losses, secret_number, guesses
    message = message.lower()
    if message.startswith("forget learned "):
        question = message[15:]
        removed = learned.pop(question, None)
        if removed is not None:
            save_memory()
            return f"Forgotten '{question}'"
        else:
            return "I never learned that one."
    elif message.startswith("teach "):
        rest = message[6:]
        if "=" in rest:
            question, answer = rest.split("=", 1)
            learned[question.strip()] = answer.strip()
            save_memory()
            return "Got it! I'll remember that."
        return "Try it like this: teach hello there = hi, Jerry!"
    elif message.startswith("add todo "):
        task = message[9:]
        todos.append(task)
        save_memory()
        return "Added:" + task
    elif message == "show todos":
        if not todos:
            return "Your to-do list is empty!"
        lines = ["Your to-do list:"]
        for number, task in enumerate(todos, 1):
            lines.append(f"{number}. {task}")
        return "\n".join(lines)
    elif message == "clear todos":
        todos.clear()
        save_memory()
        return "To-do list cleared!"
    elif message.startswith("remove todo "):
        try:
            number = int(message[12:])
        except ValueError:
            return "Try it like this: remove todo 1"
        if 1 <= number <= len(todos):
            removed = todos.pop(number - 1)
            save_memory()
            return "removed: " + removed
        return "There's no todo number " + str(number)
    elif message == "sort todos":
            todos.sort()
            save_memory()
            return("Sorted! Say 'show todos' to see them.")
    elif message == "shuffle todos":
            random.shuffle(todos)
            save_memory()
            return("Shuffled! Say 'show todos' to see the new order.")
    elif message == "joke online" or message == "online joke":
        try:
            reply = requests.get("https://v2.jokeapi.dev/joke/Any?type=twopart&safe-mode", timeout=5)
            if reply.status_code == 200:
                data = reply.json()
                if "setup" in data and "delivery" in data:
                    return f"{data['setup']} ... {data['delivery']}"
        except (requests.RequestException, KeyError, ValueError):
            return("Couldn't reach the joke site.")
        return "Sorry, I couldn't find a joke right now."
    elif message == "fact online" or message == "online fact":
            try:
                reply = requests.get("https://uselessfacts.jsph.pl/api/v2/facts/random", timeout=5)
                if reply.status_code == 200:
                    data = reply.json()
                    if "text" in data:
                        return f"{data['text']}"
            except (requests.RequestException, KeyError, ValueError):
                return("Couldn't reach the fact site.")
            return "Sorry, I couldn't find a fact right now."
    elif message.startswith("pick "):
        options = message[5:].split(",")
        options = [option.strip() for option in options if option.strip()]
        if len(options) < 2:
            return "Please provide at least two options separated by commas."
        return "I pick: " + random.choice(options)
    elif message.startswith("shout"):
        text = message.replace("shout", "").strip()
        if not text:
            return "What do you want me to shout?"
        return text.upper() + "!!!"
    elif message.startswith("count "):
        text = message[6:]
        words = text.split()
        return f"{len(words)} words, {len(text)} characters."
    elif message.startswith("repeat "):
        parts = message.split()
        try:
            times = int(parts[-1])
            text = " ".join(parts[1:-1])
        except (ValueError, IndexError):
            return "Please specify how many times to repeat."
        return " ".join([text] * times)
    elif message.startswith("average "):
        numbers = message[8:].split()
        try:
            numbers = [float(num) for num in numbers]
            if not numbers:
                return "Please provide some numbers to average."
            avg = sum(numbers) / len(numbers)
            return f"The average is: {avg}"
        except ValueError:
            return "Please provide valid numbers."
    elif message.startswith("biggest "):
        numbers = message[8:].split()
        try:
            numbers = [float(num) for num in numbers]
            if not numbers:
                return "Please provide some numbers to find the biggest."
            biggest = max(numbers)
            return f"The biggest number is: {biggest}"
        except ValueError:
            return "Please provide valid numbers."
    elif message.startswith("smallest "):
        numbers = message[9:].split()
        try:
            numbers = [float(num) for num in numbers]
            if not numbers:
                return "Please provide some numbers to find the smallest."
            smallest = min(numbers)
            return f"The smallest number is: {smallest}"
        except ValueError:
            return "Please provide valid numbers."
    elif message.startswith("password "):
        parts = message.split()
        try:
            length = int(parts[1])
        except (ValueError, IndexError):
            return "Please specify a valid length for the password."
        else:
            characters = "abcdefghijklmnopqrstuvwxyz0123456789"
            password = "".join(random.choice(characters) for _ in range(length))
            return f"Here's your random password: {password}"
    elif message.startswith("tip "):
        parts = message.split()
        try:
            bill = float(parts[1])
            percentage = float(parts[2])
        except (ValueError, IndexError):
            return "Please provide a valid bill amount and tip percentage."
        else:
            tip = bill * (percentage / 100)
            return (f"Tip: ${tip:.2f}, total: ${bill + tip:.2f}")
    elif message.startswith("table "):
        parts = message.split()
        if len(parts) < 2:
            return "Please provide a number after 'table', like: table 7"
        try:
            number = int(parts[1])
        except ValueError:
            return "Please provide a valid number for the multiplication table."
        else:
            lines = [f"Multiplication table for {number}:"]
            for count in range(1, 11):
                lines.append(f"{number} x {count} = {number * count}")
            return "\n".join(lines)
    elif message.startswith("convert "):
        parts = message.split()
        if len(parts) != 3:
            return "Please provide both degrees and unit like convert 72 f"
        try:
            degrees = float(parts[1])
        except ValueError:
            return "Please provide a valid number like convert 72 f"
        else:
                if parts[2].lower() == "f":
                    celsius = round(fahrenheit_to_celsius(degrees), 1)
                    return f"{degrees}°F is {celsius:.1f}°C"
                elif parts[2].lower() == "c":
                    fahrenheit = round(celsius_to_fahrenheit(degrees), 1)
                    return f"{degrees}°C is {fahrenheit:.1f}°F"
                else:
                    return "Please specify 'f' for Fahrenheit or 'c' for Celsius."
    elif message.startswith("squares "):
            parts = message.split()[1:]
            try:
                numbers = [float(part) for part in parts]
            except ValueError:
                return "Try it like this: squares 2 3 4"
            else:
                return (f"Squares: {' '.join(str(int(number**2)) for number in numbers)}")
    elif message.startswith("cubes "):
            parts = message.split()[1:]
            try:
                numbers = [float(part) for part in parts]
            except ValueError:
                return "Try it like this: cubes 2 3 4"
            else:
                return (f"Cubes: {' '.join(str(int(number**3)) for number in numbers)}")

    elif message.startswith("factorial "):
            parts = message.split()
            try:
                number = int(parts[1])
            except (ValueError, IndexError):
                return("Try it like this: factorial 5")
            else:
                return f"{number}! = {factorial(number)}"

    elif message.startswith("fib "):
            parts = message.split()
            try:
                number = int(parts[1])
            except (ValueError, IndexError):
                return("Try it like this: fib 7")
            else:
                return(f"Fibonacci number {number} is {fibonacci(number)}")

    elif message.startswith("palindrome check "):
            text = message[17:]
            if text == text[::-1]:
                return("Yes")
            else:
                return("No")

    elif message.startswith("vowels "):
            text = message[7:]
            total = 0
            for vowel in "aeiou":
                total += text.count(vowel)
            return(f"{total} vowels.")

    elif message.startswith("unique "):
            text = message[7:]
            words = text.split()
            return(f"{len(words)} words, {len(set(words))} unique words.")

    elif message.startswith("alphabetize "):
            words = message[12:].split()
            return "Alphabetized: " + " ".join(sorted(words))

    elif message.startswith("double "):
            parts = message.split()
            try:
                number = int(parts[1])
            except (ValueError, IndexError):
                return("Try it like this: double 3")
            else:
                steps = 0
                while number <= 1000:
                    number = number * 2
                    steps += 1
                return(f"{number} after {steps} doublings.")

    elif message.startswith("power "):
            parts = message.split()
            try:
                number = int(parts[1])
            except (ValueError, IndexError):
                return("Try it like this: power 5")
            else:
                return(f"{number} squared is {number ** 2}, cubed is {number ** 3}.")

    elif message.startswith("even or odd "):
            parts = message.split()
            try:
                number = int(parts[-1])
            except ValueError:
                return("Try it like this: even or odd 7")
            else:
                if number % 2 == 0:
                    return(f"{number} is even.")
                else:
                    return(f"{number} is odd.")

    elif message == "fizzbuzz":
        results = []
        for number in range(1, 21):
            if number % 15 == 0:
                results.append("FizzBuzz")
            elif number % 3 == 0:
                results.append("Fizz")
            elif number % 5 == 0:
                results.append("Buzz")
            else:
                results.append(str(number))
        return "Fizzbuzz:\n" + "\n".join(results)

    elif message == "evens":
            evens = [str(number) for number in range(1, 11) if number % 2 == 0]
            return " ".join(evens)

    elif message == "odds":
        odds = [str(number) for number in range(1, 11) if number % 2 !=0]
        return " ".join(odds)

    elif message == "stars":
        lines = []
        for row in range(1, 6):
            lines.append("*" * row)
        return "\n" + "\n".join(lines)

    elif message == "stars down":
            lines = []
            for row in range(5, 0, -1):
                lines.append("*" * row)
            return "\n" + "\n".join(lines)

    elif message.startswith("censor "):
            text = message[7:]
            return(text.replace("pizza", "*****"))

    elif message.startswith("initials "):
            words = message[9:].split()
            letters = [word[0].upper() for word in words if word]
            return ''.join(letters)

    elif message.startswith("longest "):
            words = message[8:].split()
            if not words:
                return "Please provide some words."
            return f"Longest word: {max(words, key=len)}"

    elif message.startswith("shortest "):
            words = message[9:].split()
            if not words:
                return "Please provide some words"
            return f"Shortest word: {min(words, key=len)}"

    elif message.startswith("abs "):
            parts = message.split()
            try:
                number = float(parts[1])
            except (ValueError, IndexError):
                return("Try it like this: abs -7")
            else:
                return(f"The absolute value of {number} is {abs(number)}.")

    elif message.startswith("share "):
            parts = message.split()
            try:
                total = int(parts[1])
                people = int(parts[2])
            except (ValueError, IndexError):
                return("Try it like this: share 17 5")
            else:
                return(f"{total // people} each, {total % people} left over.")

    elif message.startswith("all even "):
            parts = message.split()[2:]
            try:
                numbers = [int(part) for part in parts]
            except ValueError:
                return("Try it like this: all even 2 4 6")
            else:
                return "Yes" if all(number % 2 == 0 for number in numbers) else "No"

    elif message.startswith("any odd "):
            parts = message.split()[2:]
            try:
                numbers = [int(part) for part in parts]
            except ValueError:
                return("Try it like this: any odd 2 3 6")
            else:
                return "Yes" if any(number % 2 != 0 for number in numbers) else "No"

    elif message.startswith("lengths "):
            words = message[8:].split()
            lengths = {word: len(word) for word in words}
            return "\n".join(f"{word}: {length}" for word, length in lengths.items())
    elif message.startswith("last letter "):
            words = message[12:].split()
            filtered_words = [word for word in words if word]
            return " ".join(sorted(filtered_words, key=lambda word: word[-1]))
    
    elif message in learned:
        return learned[message]
    elif "hello" in message:
        return "Hello there!"
    elif "how are you" in message:
        return "I'm doing great, thanks for asking!"
    elif "my name is" in message:
        name = message.split("my name is")[-1].strip()
        save_memory()
        return "Nice to meet you, " + name.title() + "!"
    elif "what is my name" in message:
        if name:
            return "Your name is " + name.title()
        return "You haven't told me yet!"
    elif "my favorite game is" in message:
        favorite_game = message.split("my favorite game is")[-1].strip()
        save_memory()
        return "Oh, your favorite game is " + favorite_game.title() + "! That sounds fun!"
    elif "what is my favorite game" in message:
        if favorite_game:
            return "Your favorite game is " + favorite_game.title()
        return "You haven't told me your favorite game yet!"
    elif "my favorite food is" in message:
        favorite_food = message.split("my favorite food is")[-1].strip()
        save_memory()
        return "Oh, your favorite food is " + favorite_food + "! That sounds delicious!"
    elif "what is my favorite food" in message:
        if favorite_food:
            return "Your favorite food is " + favorite_food
        return "You haven't told me your favorite food yet"
    elif "my favorite campground is" in message:
        favorite_campground = message.split("my favorite campground is")[-1].strip()
        save_memory()
        return "Oh, your favorite campground is " + favorite_campground.title() + "! That sounds like a great place to visit!"
    elif "what is my favorite campground" in message:
        if favorite_campground:
            return "your favorite campground is " + favorite_campground.title()
        return "You have not told me your favorite campground yet"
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
        return "Here's what I can do:\n- Say hello / how are you\n- My name is [name] / what is my name\n- camping / pizza and camping\n- lunar\n- My favorite game/food/campground is [x]\n- What do you know about me\n- Magic 8 ball [question]\n- Joke / joke online / online joke / fact online /online fact\n- Flip a coin / roll a die\n- Rock, paper, or scissors / score\n- Guessing game\n- What time / what day\n- Calculate [number] [operator] [number]\n- Reverse [text]\n- Teach [question] = [answer]\n- Show learned / forget learned [question]\n- Add todo [task] / show todos / remove todo [number]\n- Sort todos / shuffle todos / clear todos\n- Bye\n- countdown\n- new year\n- pick [option1], [option2], ...\n- shout [text]\n- count [text]\n- repeat [text] [number]\n- average [number1] [number2] ...\n- biggest [number1] [number2] ...\n- smallest [number1] [number2] ...\n- password [length]\n- tip [bill amount] [tip percentage]\n- table [number]\n- convert [degrees] [f/c]\n- squares [number1] [number2] ...\n- cubes [number1] [number2] ...\n- factorial [number]\n- fib [number]\n- palindrome check [word]\n- vowels [text]\n- unique [word1] [word2]...\n- alphabetize [word1] [word2]...\n- double [number]: doubles until it passes 1000\n- power [number]: gives (squared), (cubed)\n- even or odd [number]\n- fizzbuzz\n- evens [1 to 10]\n- odds [1 to 10]\n- stars\n- stars down\n- censor [pizza]\n- initials [name]\n- longest [word1] [word2]...\n- shortest [word1] [word2]...\n- abs [number]\n- share [total] [number of people]\n- all even [number1] [number2]...\n- any odd [number1] [number2]...\n- lengths [word1] [word2]...\n- last letter [text]"
    elif message == "what do you know about me":
        lines = ["here's what I know about you:"]
        if name:
            lines.append("- Your name is " + name.title())
        if favorite_game:
            lines.append("- Your favorite game is " + favorite_game.title())
        if favorite_food:
            lines.append("- Your favorite food is " + favorite_food)
        if favorite_campground:
            lines.append("- Your favorite campground is " + favorite_campground.title())
        if len(lines) == 1:
            return "I don't know anything about you yet!"
        return "\n".join(lines)
    elif message == "show learned":
        lines = ["here's what I have learned:"]
        if learned:
            for question, answer in learned.items():
                lines.append(f"- {question.strip()} = {answer.strip()}")
        if len(lines) == 1:
            return "I haven't learned anything yet!"
        return "\n".join(lines)
    elif message in ["rock", "paper", "scissors"]:
        bot_choice = random.choice(["rock", "paper", "scissors"])
        if message == bot_choice:
            result = "It's a tie!"
        elif (message == "rock" and bot_choice == "scissors") or (message == "paper" and bot_choice == "rock") or (message == "scissors" and bot_choice == "paper"):
            result = "You win!"
            wins += 1
        else:
            result = "I win!"
            losses += 1
        save_memory()
        return f"I chose {bot_choice}. {result} Score: you {wins}, me {losses}"
    elif message == "score":
        return f"Score: you {wins}, me {losses}"
    elif "guessing game" in message:
        secret_number = random.randint(1, 20)
        guesses = 0
        return "I'm thinking of a number between 1 and 20. Take a guess!"
    elif secret_number != 0 and message.isdigit():
        guesse = int(message)
        guesses += 1
        if guesse < secret_number:
            return "Higher!"
        elif guesse > secret_number:
            return "Lower!"
        secret_number = 0
        return f"You got it in {guesses} guesses!"
    
    elif message == "countdown":
        lines = []
        for number in range(5, 0, -1):
            lines.append(str(number))
        lines.append("Happy New Year!")
        return "\n".join(lines)
    elif message == "new year":
        year = datetime.datetime.now().year
        return f"Happy New Year, Jerry! Welcome to {year}!"

    else:
        return random.choice(["That's interesting! Tell me more.", "Really? What else?", "Tell me more about that."])