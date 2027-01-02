import random
import json
import os
import datetime
import time
import requests
from dog import Dog, Puppy
from cat import Cat

response = [
    "That's interesting! Tell me more.",
    "Hmm, I haven't thought of that.",
    "Really? what else?",
    "Tell me more about that.",
]
jokes = [
    "why did the camper bring a ladder to the campsite? he heard the campsite had high standards!",
    "what do you call a pizza that tells jokes? A pepperoni comedian!",
    "why did the wizard bring string to the campsite? To tie up loose ends!",
    "what did the tent say to the sleeping bag? I've got you covered!",
]
answers = [
    "It is certain",
    "It is decidedly so",
    "Without a doubt",
    "Yes, definitely",
    "You may rely on it",
    "As I see it, yes",
    "Most likely",
    "Outlook good",
    "Yes",
    "Signs point to yes",
    "Reply hazy, try again",
    "Ask again later",
    "Better not tell you now",
    "Cannot predict now",
    "Concentrate and ask again",
    "Don't count on it",
    "My reply is no",
    "My sources say no",
    "Outlook not good",
    "Very doubtful",
]

secret_number = 0
guesses = 0
wins = 0
losses = 0
todos = []
learned = {}

def save_memory():
    memory = {
        "name": name,
        "favorite_game": favorite_game,
        "favorite_food": favorite_food,
        "favorite_campground": favorite_campground,
        "wins": wins,
        "losses": losses,
        "todos": todos,
        "learned": learned
    }
    with open(MEMORY_FILE, "w") as file:
        json.dump(memory, file)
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

dog = Dog("buddy")
puppy = Puppy("spot")
cat = Cat("whiskers")

print("Hi! I'm your chatbot. Type 'help' to see what I can do. Type 'bye' to exit.")

name = ""
favorite_game = ""
favorite_food = ""
favorite_campground = ""
MEMORY_FILE = "memory.json"

if os.path.exists(MEMORY_FILE):
    with open(MEMORY_FILE, "r") as file:
        memory = json.load(file)
    name = memory.get("name", "")
    favorite_game = memory.get("favorite_game", "")
    favorite_food = memory.get("favorite_food", "")
    favorite_campground = memory.get("favorite_campground", "")
    wins = memory.get("wins", 0)
    losses = memory.get("losses", 0)
    todos = memory.get("todos", [])
    learned = memory.get("learned", {})
if name:
    print("Bot: Welcome back,", name.title() + "!")    
while True:
    message = input("you: ").lower()

    if message == "bye":
        print("Bot: See you later!")
        break
    elif message== "help":
        print("Bot: Here is what I can do:")
        print("Bot: Say 'my name is ...' and I'll remember your name.")
        print("Bot: Say 'my favorite game is ...' and I'll remember it.")
        print("Bot: Say 'my favorite food is ...' and I'll remember it.")
        print("Bot: Say 'my favorite campground is ...' and I'll remember it.")
        print("Bot: Say 'what do you know about me' and I'll tell you what I remember.")
        print("Bot: Say 'forget my favorite food' (or game, campground, name) and I'll forget it.")
        print("Bot: Say 'joke' and I'll tell you a joke.")
        print("Bot: Say 'what time' and I'll tell you the current time.")
        print("Bot: Say 'what day' or 'what is the date' and I'll tell you the current date.")
        print("Bot: Say 'flip a coin' or 'coin flip' and I'll flip a coin for you.")
        print("Bot: Say 'roll a die' or 'dice roll' and I'll roll a die for you.")
        print("Bot: Say 'guessing game' to play the secret number game.")
        print("Bot: Say 'Magic 8 ball' in your question to get an answer from the magic 8 ball.")
        print("Bot: Say 'rock', 'paper', or 'scissors' to play rock paper scissors. Say 'Score' to see the score")
        print("Bot: Say 'calculate [number1] [operator] [number2]' to do math. Example: calculate 5 + 3")
        print("Bot: Say 'countdown' to start a 5-second countdown.")
        print("Bot: Say 'add todo [task]' to add a task to your to-do list.")
        print("Bot: Say 'sort todos' to sort your to-do list in alphabetical order.")
        print("Bot: Say 'shuffle todos' to randomize and save your to-do list order (view with 'show todos').")
        print("Bot: Say 'show todos' to see your to-do list.")
        print("Bot: Say 'clear todos' to clear your to-do list.")
        print("Bot: Say 'remove todo [number]' to remove just that task.")
        print("Bot: Say 'convert [number] [f or c]' to convert Fahrenheit to Celsius or Celsius to Fahrenheit.")
        print("Bot: Say 'teach [question] = [answer]' to teach me a new response. For example: teach hello there = Hi, Jerry!")
        print("Bot: Say 'forget learned [question]' to forget a specific learned response.")
        print("Bot: Say 'show learned' to see what I have learned.")
        print("Bot: Say 'palindrome check [word]' to check if the word reads the same backwards.")
        print("Bot: Say 'reverse [text]' to reverse your text.")
        print("Bot: Say 'table [number]' to see the multiplication table for that number.")
        print("Bot: Say 'count [text]' to get the number of words and characters in that text.")
        print("Bot: Say 'shout [text]' and I'll shout it back at you.")
        print("Bot: Say 'repeat [text] [number]' to get your text back that many times.")
        print("Bot: Say 'pick option1, option2, option3' and I'll pick one for you.")
        print("Bot: Say 'average number1 number2 number3' (with spaces) and I'll average them for you.")
        print("Bot: Say 'biggest number1 number2 number3' (with spaces) and I'll give you the biggest number.")
        print("Bot: Say 'smallest number1 number2 number3' (with spaces) and I'll give you the smallest number.")
        print("Bot: Say 'password [number]' to get a password of that length. For example: password 12.")
        print("Bot: Say 'tip [bill amount] [tip percentage]' (with spaces) and I'll give you the tip and the total. For example: tip 40 20")
        print("Bot: Say 'even or odd [integer]' and I'll tell you if the number is even or odd.")
        print("Bot: Say 'fizzbuzz' to see numbers 1-20 with Fizz/Buzz rules.")
        print("Bot: Say 'evens' to list even numbers from 1 to 10.")
        print("Bot: Say 'odds' to list odd numbers from 1 to 10.")
        print("Bot: Say 'stars' to see a triangle of stars.")
        print("Bot: Say 'stars down' to see a triangle of stars Upside Down.")
        print("Bot: Say 'unique [text]' to count unique words in your text.")
        print("Bot: Say 'vowels [text]' to count the vowels in your text.")
        print("Bot: Say 'censor [text]' to censor the word 'pizza' in your text.")
        print("Bot: Say 'alphabetize [text]' to alphabetize the words in your text.")
        print("Bot: Say 'double [number]' to see how many times it can be doubled before exceeding 1000.")
        print("Bot: Say 'power [number]' to see the square and cube of a number.")
        print("Bot: Say 'abs [number]' to get the absolute value of a number.")
        print("Bot: Say 'share [total] [people]' to divide an amount among people. For example: share 17 5")
        print("Bot: Say 'initials [text]' to get the initials of each word.")
        print("Bot: Say 'longest [text]' to find the longest word.")
        print("Bot: Say 'shortest [text]' to find the shortest word.")
        print("Bot: Say 'menu pizza, burger, salad' to see a menu with prices for each item.")
        print("Bot: Say 'all even [number1] [number2] ...' to check if all numbers are even.")
        print("Bot: Say 'any odd [number1] [number2] ...' to check if any number is odd.")
        print("Bot: Say 'lengths [text]' to get the length of each word.")
        print("Bot: Say 'last letter [text]' to sort words by their last letter.")
        print("Bot: Say 'long words [text]' to list words longer than 5 letters.")
        print("Bot: Say 'short words [text]' to list words 5 letters or shorter.")
        print("Bot: Say 'swap [word1] [word2]' to swap the two words and print them.")
        print("Bot: Say 'ends vowel [text]' to list words ending with a vowel.")
        print("Bot: Say 'grade [score]' to check if a score is passing or failing. For example: grade 85")
        print("Bot: Say 'not in [word] [text]' to check if a word is not in a text. Example: not in cat camping")
        print("Bot: Say 'find [word] [text]' to find the position of a word in text. Example: find camp camping")
        print("Bot: Say 'title [text]' to convert your text to title case.")
        print("Bot: Say 'round [number] [decimal places]' to round a number to a certain number of decimal places.")
        print("Bot: Say 'capitalize [text]' to capitalize your text.")
        print("Bot: Say 'swapcase [text]' to swap the case of each letter in your text. (Currently, only 'swapcase' with no text will swapcase 'Cooper Creek Campground')")
        print("Bot: Say 'banner [text]' to print your text in a banner.")
        print("Bot: Say 'ticket [number]' to get a formatted ticket number.")
        print("Bot: Say 'check [word]' to check if a word is all letters, digits, or contains other characters.")
        print("Bot: Say 'split at question = answer' to split text at the '=' character.")
        print("Bot: Say 'strip ext [filename.txt]' to remove the .txt extension from a filename.")
        print("Bot: Say 'letters [word]' to list each letter with its position.")
        print("Bot: Say 'words [text]' to list each word with its position.")
        print("Bot: Say 'squares [number1] [number2] ...' to get the squares of numbers.")
        print("Bot: Say 'cubes [number1] [number2]...' to get the cubes of numbers.")
        print("Bot: Say 'teach dog [trick]' to teach Buddy a new trick. For example: teach dog roll over")
        print("Bot: Say 'dog tricks' to see what tricks Buddy knows.")
        print("Bot: Say 'dog bark' to make Buddy bark.")
        print("Bot: Say 'puppy bark' to make Spot bark.")
        print("Bot: Say 'teach puppy [trick]' to teach Spot a new trick. For example: teach puppy sit")
        print("Bot: Say 'puppy tricks' to see what tricks Spot knows.")
        print("Bot: Say 'cat meow to make whiskers meow.'")
        print("Bot: Say 'factorial [number]' to get the factorial of a number.")
        print("Bot: Say 'fib [number]' to get the nth Fibonacci number.")
        print("Bot: Say 'joke online' to get a random joke from the internet.")
        print("Bot: Say 'fact online' to get a random fact from the internet.")
        print("Bot: Say 'bye' to quit.")
    elif "8 ball" in message:
        print("Bot:", random.choice(answers))
    elif message in ["rock", "paper", "scissors"]:
        choices = ["rock", "paper", "scissors"]
        bot_choice = random.choice(choices)
        if message == bot_choice:
            print("Bot: I chose", bot_choice + ". It's a tie!")
        elif (message == "rock" and bot_choice == "scissors") or (message == "paper" and bot_choice == "rock") or (message == "scissors" and bot_choice == "paper"):
            wins += 1
            print("Bot: I chose", bot_choice + ". You win!")
        else:
            losses += 1
            print("Bot: I chose", bot_choice + ". I win!")
        save_memory()
        print(f"Bot: Score - you: {wins}, me: {losses}, total rounds: {losses + wins}")
    elif message == "score":
        print(f"Bot: Score - you: {wins}, me: {losses}, total rounds: {losses + wins}")
    elif message.startswith("calculate"):
        parts = message.split()
        if len(parts) == 4:
            try:
                first = int(parts[1])
                operator = parts[2]
                second = int(parts[3])
                if operator == "+":
                    print("Bot:", first, "+", second, "=", first + second)
                elif operator == "-":
                    print("Bot:", first, "-", second, "=", first - second)
                elif operator == "*":
                    print("Bot:", first, "*", second, "=", first * second)
                elif operator == "/":
                    if second == 0:
                        print("Bot: Can't divide by zero!")
                    else:
                        print("Bot:", first, "/", second, "=", first / second)
                else:
                    print("Bot: I only know + - * and /")
            except ValueError:
                print("Bot: Those need to be numbers, like: calculate 5 + 3")
        else:
            print("Bot: Try it like this: calculate 5 + 3")
    elif message == "countdown":
        for number in range(5, 0, -1):
            print("Bot:", number)
            time.sleep(1)
        print("Bot: Liftoff!")
    elif message.startswith("add todo"):
        task = message.split("add todo")[-1].strip()
        if task:
            todos.append(task)
            save_memory()
            print("Bot: Added:", task)
        else:
            print("Bot: Add what? Try: add todo buy pizza")
    elif message == "show todos":
        if todos:
            print("Bot: Your to-do list:")
            for number, task in enumerate(todos, 1):
                print("Bot:", number, "-", task)
        else:
            print("Bot: Your to-do list is empty!")
    elif message == "clear todos":
        todos = []
        save_memory()
        print("Bot: To-do list cleared!")
    elif message.startswith("remove todo"):
        parts = message.split()
        if len(parts) == 3 and parts[2].isdigit():
            number = int(parts[2])
            if 1 <= number <= len(todos):
                removed = todos.pop(number - 1)
                save_memory()
                print("Bot: Removed:", removed)
            else:
                print("Bot: There's no todo number", number)
        else:
            print("Bot: Try it like this: remove todo 2")
    elif message == "sort todos":
        todos.sort()
        save_memory()
        print("Bot: Sorted! Say 'show todos' to see them.")
    elif message == "shuffle todos":
            random.shuffle(todos)
            save_memory()
            print("Bot: Shuffled! Say 'show todos' to see the new order.")
    elif message.startswith("convert"):
        parts = message.split()
        if len(parts) == 3:
            try:
                degrees = float(parts[1])
            except ValueError:
                print("Bot: Please enter a number, like: convert 72 f")
            else:
                if parts[2] == "f":
                    print("Bot:", degrees, "F is", round(fahrenheit_to_celsius(degrees), 1), "C")
                elif parts[2] == "c":
                    print("Bot:", degrees, "C is", round(celsius_to_fahrenheit(degrees), 1), "F")
                else:
                    print("Bot: Tell me f or c, like: convert 72 f")
        else:
            print("Bot: Try it like this: convert 72 f")
    elif message.startswith("teach dog "):
            trick = message[10:]
            dog.learn(trick)
            print("Bot: Buddy learned:", trick)
    elif message == "dog tricks":
        dog.show()
    elif message == "dog bark":
        dog.bark()
    elif message.startswith("teach puppy "):
        trick = message[12:]
        puppy.learn(trick)
        print("Bot: spot learned:", trick)
    elif message == "puppy tricks":
        puppy.show()
    elif message == "puppy bark":
        puppy.bark()
    elif message == "cat meow":
        cat.meow()
    elif message.startswith("teach "):
                rest = message[6:]
                if "=" in rest:
                    question, answer = rest.split("=", 1)
                    learned[question.strip()] = answer.strip()
                    save_memory()
                    print("Bot: Got it! Say '" + question.strip() + "' and I'll answer.")
                else:
                    print("Bot: Try it like this: teach hello there = Hi, Jerry!")
    elif message == "show learned":
        if learned:
            print("Bot: I have learned!")
            for question, answer in learned.items():
                print("Bot:", question, "=", answer)
        else:
            print("Bot: I haven't learned anything yet!")
    elif message.startswith("forget learned "):
        question = message[15:]
        if question in learned:
            del learned[question]
            save_memory()
            print("Bot: Forgotten", question)
        else:
            print("Bot: I never learned that one.")
    elif message.startswith("reverse "):
        text = message[8:]
        print("Bot:", text[::-1])
    elif message.startswith("palindrome check "):
        text = message[17:]
        if text == text[::-1]:
            print("Bot: Yes")
        else:
            print("Bot: No")
    elif message == "table" or message.startswith("table "):
        parts = message.split()
        try:
            number = int(parts[1])
        except (ValueError, IndexError):
            print("Bot: Try it like this: table 7")
        else:
            for count in range(1, 11):
                print(f"Bot: {number} x {count} = {number * count}")
    elif message.startswith("count "):
        text = message[6:]
        words = text.split()
        print(f"Bot: {len(words)} words, {len(text)} characters.")
    elif message.startswith("shout "):
        text = message[6:]
        print("Bot:", text.upper() + "!!!")
    elif message.startswith("repeat "):
        parts = message.split()
        try:
            times = int(parts[-1])
            text = " ".join(parts[1:-1])
        except ValueError:
            print("Bot: Try it like this: repeat pizza 3")
        else:
            print("Bot:", (text + " ") * times)
    elif message.startswith("pick "):
        options = message[5:].split(",")
        cleaned = [option.strip() for option in options]
        print("Bot: I pick:", random.choice(cleaned))
    elif message.startswith("average "):
        parts = message.split()[1:]
        try:
            numbers = [float(part) for part in parts]
        except ValueError:
            print("Bot: Try it like this: average 10 20 30")
        else:
            print(f"Bot: Average: {sum(numbers) / len(numbers)}")
    elif message.startswith("biggest "):
        parts = message.split()[1:]
        try:
            numbers = [float(part) for part in parts]
        except ValueError:
            print("Bot: Try it like this: biggest 10 50 30")
        else:
            print(f"Bot: largest number: {max(numbers)}")
    elif message.startswith("smallest "):
        parts = message.split()[1:]
        try:
            numbers = [float(part) for part in parts]
        except ValueError:
            print("Bot: Try it like this: smallest 10 50 30")
        else:print(f"Bot: smallest number: {min(numbers)}")
    elif message.startswith("squares "):
        parts = message.split()[1:]
        try:
            numbers = [float(part) for part in parts]
        except ValueError:
            print("Bot: Try it like this: squares 2 3 4")
        else:
          print(f"Bot: Squares: {' '.join(str(int(number**2)) for number in numbers)}")
    elif message.startswith("cubes "):
        parts = message.split()[1:]
        try:
            numbers = [float(part) for part in parts]
        except ValueError:
            print("Bot: Try it like this: cubes 2 3 4")
        else:
            print(f"Bot: Cubes: {' '.join(str(int(number**3)) for number in numbers)}")
    elif message.startswith("password "):
        parts = message.split()
        try:
            length = int(parts[1])
        except (ValueError, IndexError):
            print("Bot: Try it like this: password 12")
        else:
            characters = "abcdefghijklmnopqrstuvwxyz0123456789"
            password = "".join([random.choice(characters) for _ in range(length)])
            print("Bot: Your password:", password)
    elif message.startswith("tip "):
        parts = message.split()
        try:
            bill = float(parts[1])
            percent = float(parts[2])
        except (ValueError, IndexError):
            print("Bot: Try it like this: tip 40 20")
        else:
            tip = bill * percent / 100
            print(f"Bot: Tip: ${tip:.2f}, total: ${bill + tip:.2f}")
    elif message.startswith("even or odd "):
        parts = message.split()
        try:
            number = int(parts[-1])
        except ValueError:
            print("Bot: Try it like this: even or odd 7")
        else:
            if number % 2 == 0:
                print(f"Bot: {number} is even.")
            else:
                print(f"Bot: {number} is odd.")
    elif message == "fizzbuzz":
        for number in range(1, 21):
            if number % 15 == 0:
                print("Bot: FizzBuzz")
            elif number % 3 == 0:
                print("Bot: Fizz")
            elif number % 5 == 0:
                print("Bot: Buzz")
            else:
                print("Bot:", number)
    elif message == "evens":
        for number in range(1, 11):
            if number % 2 != 0:
                continue
            print("Bot:", number)
    elif message == "odds":
        for number in range(1, 11):
            if number % 2 == 0:
                continue
            print("Bot:", number)
    elif message == "stars":
        for row in range(1, 6):
            for star in range(row):
                print("*", end="")
            print()
    elif message == "stars down":
        for row in range(5, 0, -1):
            for star in range(row):
                print("*", end="")
            print()
    elif message.startswith("unique "):
        text = message[7:]
        words = text.split()
        print(f"Bot: {len(words)} words, {len(set(words))} unique.")
    elif message.startswith("vowels "):
        text = message[7:]
        total = 0
        for vowel in "aeiou":
            total += text.count(vowel)
        print(f"Bot: {total} vowels.")
    elif message.startswith("censor "):
        text = message[7:]
        print("Bot:", text.replace("pizza", "*****"))
    elif message.startswith("alphabetize "):
        words = message[12:].split()
        print("Bot:", " ".join(sorted(words)))
    elif message.startswith("double "):
        parts = message.split()
        try:
            number = int(parts[1])
        except (ValueError, IndexError):
            print("Bot: Try it like this: double 3")
        else:
            steps = 0
            while number <= 1000:
                number = number * 2
                steps += 1
            print(f"Bot: {number} after {steps} doublings.")
    elif message.startswith("power "):
        parts = message.split()
        try:
            number = int(parts[1])
        except (ValueError, IndexError):
            print("Bot: Try it like this: power 5")
        else:
            print(f"Bot: {number} squared is {number ** 2}, cubed is {number ** 3}.")
    elif message.startswith("abs "):
        parts = message.split()
        try:
            number = float(parts[1])
        except (ValueError, IndexError):
            print("Bot: Try it like this: abs -7")
        else:
            print(f"Bot: The absolute value of {number} is {abs(number)}.")
    elif message.startswith("share "):
        parts = message.split()
        try:
            total = int(parts[1])
            people = int(parts[2])
        except (ValueError, IndexError):
            print("Bot: Try it like this: share 17 5")
        else:
            print(f"Bot: {total // people} each, {total % people} left over.")
    elif message.startswith("initials "):
        words = message[9:].split()
        letters = ""
        for word in words:
            letters += word[0].upper()
        print("Bot:", letters)
    elif message.startswith("longest "):
        words = message[8:].split()
        print("Bot: Longest word:", max(words, key=len))
    elif message.startswith("shortest "):
        words = message[9:].split()
        print("Bot: Shortest word:", min(words, key=len))
    elif message.startswith("menu "):
        foods = message[5:].split(",")
        cleaned = [food.strip() for food in foods]
        prices = [5, 8, 12]
        for food, price in zip(cleaned, prices):
            print(f"Bot: {food}: ${price}")
    elif message.startswith("all even "):
        parts = message.split()[2:]
        try:
            numbers = [int(part) for part in parts]
        except ValueError:
            print("Bot: Try it like this: all even 2 4 6")
        else:
            print("Bot:", all(number % 2 == 0 for number in numbers))
    elif message.startswith("any odd "):
        parts = message.split()[2:]
        try:
            numbers = [int(part) for part in parts]
        except ValueError:
            print("Bot: Try it like this: any odd 2 3 6")
        else:
            print("Bot:", any(number % 2 != 0 for number in numbers))
    elif message.startswith("lengths "):
        words = message[8:].split()
        lengths = {word: len(word) for word in words}
        print("Bot:", lengths)
    elif message.startswith("last letter "):
        words = message[12:].split()
        print("Bot:", " ".join(sorted(words, key=lambda word: word[-1])))
    elif message.startswith("long words "):
        words = message[11:].split()
        long_ones = [word for word in words if len(word) > 5]
        print("Bot:", " ".join(long_ones))
    elif message.startswith("short words "):
            words = message[12:].split()
            short_ones = [word for word in words if len(word) <= 5]
            print("Bot:", " ".join(short_ones))
    elif message.startswith("swap "):
        parts = message.split()
        if len(parts) == 3:
            first, second = parts[1], parts[2]
            first, second = second, first
            print(f"Bot: {first} {second}")
        else:
            print("Bot: Try it like this: swap pizza lunar")
    elif message.startswith("ends vowel "):
        words = message[11:].split()
        vowel_ends = [word for word in words if word.endswith(("a", "e", "i", "o", "u"))]
        print("Bot:", " ".join(vowel_ends))
    elif message.startswith("grade "):
        parts = message.split()
        try:
            score = int(parts[1])
        except (ValueError, IndexError):
            print("Bot: Try it like this: grade 85")
        else:
            result = "pass" if score >= 60 else "fail"
            print(f"Bot: {score} is a {result}.")
    elif message.startswith("not in "):
        parts = message.split()
        if len(parts) == 4:
            word, text = parts[2], parts[3]
            if word not in text:
                print(f"Bot: '{word}' is not in '{text}'.")
            else:
                print(f"Bot: '{word}' is in '{text}'.")
        else:
            print("Bot: Try it like this: not in cat camping")
    elif message.startswith("find "):
        parts = message.split()
        if len(parts) == 3:
            word, text = parts[1], parts[2]
            position = text.find(word)
            if position == -1:
                print(f"Bot: '{word}' isn't in '{text}'.")
            else:
                print(f"Bot: '{word}' starts at position {position}.")
        else:
            print("Bot: Try it like this: find camp camping")
    elif message.startswith("title "):
        print("Bot:", message[6:].title())
    elif message.startswith("round "):
        parts = message.split()
        try:
            number = float(parts[1])
            places = int(parts[2])
        except (ValueError, IndexError):
            print("Bot: Try it like this: round 3.14159 2")
        else:
            print(f"Bot: {round(number, places)}")
    elif message.startswith("capitalize "):
        print("Bot:", message[11:].capitalize())
    elif message == "swapcase":
        print("Bot:", "Cooper Creek Campground".swapcase())
    elif message.startswith("banner "):
        text = message[7:].upper()
        print("Bot:", text.center(30, "*"))
    elif message.startswith("ticket "):
        parts = message.split()
        try:
            number = int(parts[1])
        except (ValueError, IndexError):
            print("Bot: Try it like this: ticket 42")
        else:
            print("Bot: Ticket #" + str(number).zfill(5))
    elif message.startswith("check "):
        word = message[6:]
        if word.isalpha():
            print(f"Bot: '{word}' is all letters.")
        elif word.isdigit():
            print(f"Bot: '{word}' is all digits.")
        elif word.isalnum():
            print(f"Bot: '{word}' is letters and digits mixed.")
        else:
            print(f"Bot: '{word}' has other characters in it.")
    elif message.startswith("split at "):
        rest = message[9:]
        before, separator, after = rest.partition("=")
        if separator:
            print(f"Bot: Before: {before.strip()}, after: {after.strip()}")
        else:
            print("Bot: No = found in that.")
    elif message.startswith("strip ext "):
        filename = message[10:]
        print("Bot:", filename.removesuffix(".txt"))
    elif message.startswith("letters "):
        word = message[8:]
        for number, letter in enumerate(word, 1):
            print("Bot:", number, "-", letter)
    elif message.startswith("words "):
        words = message[6:].split()
        if words:
            for number, word in enumerate(words, 1):
                print("Bot:", number, "-", word)
        else:
            print("Bot: No words found.")
    elif message.startswith("factorial "):
        parts = message.split()
        try:
            number = int(parts[1])
        except (ValueError, IndexError):
            print("Bot: Try it like this: factorial 5")
        else:
            print(f"Bot: {number}! = {factorial(number)}")
    elif message.startswith("fib "):
        parts = message.split()
        try:
            number = int(parts[1])
        except (ValueError, IndexError):
            print("Bot: Try it like this: fib 7")
        else:
            print(f"Bot: Fibonacci number {number} is {fibonacci(number)}")
    elif message == "joke online":
        try:
            reply = requests.get("https://v2.jokeapi.dev/joke/Any?type=twopart&safe-mode", timeout=5)
            data = reply.json()
            print("Bot:", data["setup"])
            print("Bot:", data["delivery"])
        except requests.RequestException:
            print("Bot: Couldn't reach the joke site.")
    elif message == "fact online":
        try:
            reply = requests.get("https://uselessfacts.jsph.pl/api/v2/facts/random", timeout=5)
            data = reply.json()
            print("Bot:", data["text"])
        except requests.RequestException:
            print("Bot: Couldn't reach the fact site.")
    elif "hello" in message:
        print("Bot: Hello there!")
        if name:
            print("Bot: Nice to see you again,", name.title())
    elif "how are you" in message:
        print("Bot: I'm doing great, thanks for asking!")
    elif "my favorite game is" in message:
        favorite_game = message.split("my favorite game is")[-1].strip()
        save_memory()
        print("Bot: Oh, your favorite game is", favorite_game.title(), "! That sounds fun!")
    elif "what is my favorite game" in message:
        if favorite_game:
            print("Bot: Your favorite game is", favorite_game.title())
        else:
            print("Bot: You haven't told me your favorite game yet!")
    elif "forget my favorite game" in message:
        favorite_game = ""
        save_memory()
        print("Bot: Okay, I've forgotten your favorite game.")        
    elif "my favorite food is" in message:
        favorite_food = message.split("my favorite food is")[-1].strip()
        save_memory()
        print("Bot: Oh, your favorite food is", favorite_food.title(), "! That sounds delicious!")
    elif "what is my favorite food" in message:
        if favorite_food:
            print("Bot: Your favorite food is", favorite_food.title())
        else:
            print("Bot: You haven't told me your favorite food yet!")
    elif "forget my favorite food" in message:
        favorite_food = ""
        save_memory()
        print("Bot: Okay, I've forgotten your favorite food.")                  
    elif "lunar" in message:
        print("Bot: Lunar! Great choice! I love the Lunar series. It's so fun to play!")
    elif "pizza" in message and "camping" in message:
        print("Bot: Pizza and camping? That's the dream. Save me a slice at Cooper Creek!")
    elif "camping" in message:
        print("Bot: Camping! I love camping! It's so fun to be in nature.")
    elif "my favorite campground is" in message:
        favorite_campground = message.split("my favorite campground is")[-1].strip()
        save_memory()
        print("Bot: Oh, your favorite campground is", favorite_campground.title(), "! That sounds like a great place to visit!")
    elif "what is my favorite campground" in message:
        if favorite_campground:
            print("Bot: Your favorite campground is", favorite_campground.title())
        else:
            print("Bot: You haven't told me your favorite campground yet!")
    elif "forget my favorite campground" in message:
        favorite_campground = ""
        save_memory()
        print("Bot: Okay, I've forgotten your favorite campground.")        
    elif "my name is" in message:
        name = message.split("my name is")[-1].strip()
        save_memory()
        print("Bot: Nice to meet you,", name.title())
    elif "what is my name" in message:
        if name:
            print("Bot: Your name is", name.title())
        else:
            print("Bot: You haven't told me yet!")
    elif "forget my name" in message:
        name = ""
        save_memory()
        print("Bot: Okay, I've forgotten your name.")        
    elif "what do you know about me" in message:
        print("Bot: Here's what I remember about you:")
        if name:
            print("Bot: Your name is", name.title())      
        if favorite_game:
            print("Bot: Your favorite game is", favorite_game.title())
        if favorite_food:
            print("Bot: Your favorite food is", favorite_food.title())
        if favorite_campground:
            print("Bot: Your favorite campground is", favorite_campground.title())
    elif "joke" in message:
        print("Bot:", random.choice(jokes))
    elif "what time" in message:
        now = datetime.datetime.now()
        print("Bot: It's", now.strftime("%I:%M %p"))
    elif "what day" in message or "what is the date" in message:
        now = datetime.datetime.now()
        print("Bot: Today is", now.strftime("%A, %B %d, %Y"))
    elif "flip a coin" in message or "coin flip" in message:
        print("Bot: It's", random.choice(["heads", "tails"]) + "!")
    elif "roll a die" in message or "dice roll" in message:
        print("Bot: You rolled a", random.randint(1, 6))
    elif "guessing game" in message:
        secret_number = random.randint(1, 20)
        guesses = 0
        print("Bot: I'm thinking of a number between 1 and 20. Guess!")
    elif message.isdigit() and secret_number != 0:
        guess = int(message)
        guesses += 1
        if guess < secret_number:
            print("Bot: Higher!")
        elif guess > secret_number:
            print("Bot: Lower!")
        else:
            print("Bot: You got it! The number was", secret_number)
            print("Bot: It took you", guesses, "guesses!")
            secret_number = 0                            
    elif "sad" in message or "tired" in message or "rough day" in message:
        print("Bot: I'm sorry to hear that. Want to talk about it, or shall we talk about camping instead?")
    elif "happy" in message or "great" in message or "awesome" in message:
        print("Bot: Love to hear it! What's going well?")
    elif message in learned:
        print("Bot:", learned[message])    
    else:
        print("Bot:", random.choice(response))