class Human:
    def __init__(self, name):
        self.name = name

class Car:
    def __init__(self, passengers):
        self.passengers = passengers

h1 = Human("Arthur")
h2 = Human("Kate")
h3 = Human("Volodymyr")


car = Car([h1, h2, h3])

print(car.passengers[1].name)
print(car.passengers[0].name)
print(car.passengers[2].name)