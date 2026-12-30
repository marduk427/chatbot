class Dog:
    def __init__(self, name):
        self.name = name
        self.trick = []

    def learn(self, trick):
        self.trick.append(trick)

    def show(self):
        print("Bot:", self.name, "knows:", ", ".join(self.trick))

    def bark(self):
        print("Bot:", self.name, "says woof!")
class Puppy(Dog):
    def bark(self):
        print("Bot:", self.name, "says yip!")