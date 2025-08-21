import pandas as pd

class Car:
    def __init__(self, brand, price, model):
        self.brand = brand
        self.price = price
        self.model = model

    def __str__(self):
        return f"{self.brand} {self.model} - ${self.price}"

class Showroom:
    def __init__(self):
        self.cars = []

    def add_car(self, car):
        self.cars.append(car)

    def view_cars(self):
        for car in self.cars:
            print(car)

    def car_details(self, brand):
        for car in self.cars:
            if car.brand.lower() == brand.lower():
                print(car)
                return
        print("Car not found")

    def sell_car(self, brand):
        for car in self.cars:
            if car.brand.lower() == brand.lower():
                self.cars.remove(car)
                print(f"Sold: {car}")
                return
        print("Car not available")

try:
    showroom = Showroom()
    showroom.add_car(Car("BMW", 50000, "X5"))
    showroom.add_car(Car("Audi", 60000, "Q7"))
    showroom.view_cars()       # show all
    showroom.car_details("BMW")
    showroom.sell_car("BMW")
    showroom.view_cars()       # remaining cars
except Exception as e:
    print("Error:", e)
