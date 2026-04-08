class vehicle:

    def start(self):
        pass

class car(vehicle):

    def start(self):
        print("car starts with key")

class bike(vehicle):

    def start(self):
        print("Bike starts with kick")

c = car()
c.start()

b = bike()
b.start()