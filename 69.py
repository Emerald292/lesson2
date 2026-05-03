class Human:
    def __init__(self, name, energy=120, money=30, knowledge=90):
        self.name = name
        self.energy = energy
        self.money = money
        self.knowledge = knowledge

    def hi(self):
        print("Привіт моє імя", self.name)

    def study(self):
        if self.energy >= 20:
            self.knowledge += 10
            self.energy -= 20
            print(self.name, "Повчився і отримав знання!")
        else:
            print(self.name, "Я дуже втомився.")

    def work(self):
        if self.energy >= 30:
            self.energy -= 30
            self.money += 20
            print(self.name, "попрацював і заробив гроші!")
        else:
            print(self.name, "Я дуже втомився.")

    def relax(self):
        self.energy = min(120, self.energy + 40)
        print(self.name, "відпочив і маю енергію!")

    def status(self):
        print(f"{self.name} → Energy: {self.energy}, Money: {self.money}, Knowledge: {self.knowledge}")


class Car:
    def __init__(self, passengers):
        self.passengers = passengers

    def hi_all_passengers(self):
        for p in self.passengers:
            p.hi()


h1 = Human("Arthur")
h2 = Human("Kate")
h3 = Human("Volodymyr")

c = Car([h1, h2, h3])
c.hi_all_passengers()

h1.study()
h1.status()

h2.work()
h2.status()

h3.relax()
h3.status()


