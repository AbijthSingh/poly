from abc import ABC, abstractmethod
class shape(ABC):

    @abstractmethod
    def start(self):
        pass
class circle(shape):
    def start(self):
        print("circle is no face")

class square(shape):
    def start(self):
        print("square is four face")

c = circle()
c.start()

s = square()
s.start()