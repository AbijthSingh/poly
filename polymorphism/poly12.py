class salary:
    def start(self):
        pass
class Developer(salary):
    def start(self):
        print("developer salary is 150000")
class Manager(salary):
    def start(self):
        print("Manager salary is 200000")

c = Developer()
c.start()

d = Manager()
d.start()