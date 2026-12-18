class Bird:
    def fly(self):
        print("Bird can fly")

class Penguin(Bird):
    def fly(self):
        print("Penguin Cannot fly")


Bird().fly()
Penguin().fly()