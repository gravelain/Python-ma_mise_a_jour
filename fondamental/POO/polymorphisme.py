
from abc import ABC, abstractmethod


class Animal(ABC):
    def __init__(self, name):
        self.name = name

    @abstractmethod
    def make_sound(self):
        pass

class Dog(Animal):
    def __init__(self, name):
        super().__init__(name)

    def make_sound(self):
        return "Woof! Woof!"

    def __repr__(self):
        return self.name

class Bird(Animal):
    def __init__(self, name):
        super().__init__(name)

    def make_sound(self):
        return "Chirp! Chirp!"

    def __str__(self):
        return f"{self.name} is a bird that says: {self.make_sound()}"


chien = Dog("Rockie")
oiseau = Bird("Tweety")

animal_list = [chien, oiseau]

for animal in animal_list:
    print(f"{animal.name} says: {animal.make_sound()}")

print(
"-------------------"   
)

print(chien)
print(oiseau)

print(oiseau.name)