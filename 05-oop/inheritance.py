class Vehicle:
    def start(self):
        print("Vehicle Started:")

class Bike(Vehicle):
    def ring_bell(self):
        print("Ring ring!")


b =Bike()
b.start()
b.ring_bell()
