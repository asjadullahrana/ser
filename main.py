from abc import ABC, abstractmethod
class Animal(ABC):
    def move(self):
        pass
class Human(Animal):
    def move (self):
        print("I can walk and run")
class snake(Animal):
    def move (self):
        print("I can crawl")
class cat(Animal):
    def move (self):
        print("I can walk and run on 4 legs")
class lion(Animal):
    def move (self):
        print("I can walk and run on 4 legs and Roar")
R = Human()
R.move()
K = snake()
K.move()
C = cat()
C.move()
L = lion()
L.move()


    