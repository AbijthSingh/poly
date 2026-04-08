from abc import ABC, abstractmethod
class animal(ABC):

    @abstractmethod
    def start(self):
        pass
class dog(animal):
    def start(self):
        print("dog is very helpfull")

class cat(animal):
    def start(self):
        print("cat is very small")

d = dog()
d.start()

c = cat()
c.start()