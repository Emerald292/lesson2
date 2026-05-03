class Writer:
    def __init__(self, price, color, brand):
        self.price = price
        self.color = color
        self.brand = brand

    def draw(self):
        print("пише щось", self.color,"кольором")

    def get_info(self):
        print(f"Маркер бренду {self.brand} ціна: {self.price} грн,колір:{self.color}")

    def refill(self, new_prize):
        self.price = new.price
        print(f"Маркер заправлено! Нова ціна: {self.prize} грн")


w = Marker(price13.0, color:"Синім", brand="BIC")
w2 = Marker(price23.0, color:"Червоним", brand="Pilot")
w=draw()
w2.draw()


w=get_info()
w2.get_info()

w=refill(15.0)
w=get_info()


