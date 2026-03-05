from vehicle import Vehicle
class Vehicle:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

    def drive(self):
        print(f"The {self.brand} {self.model} is driving.")


class Car(Vehicle):
    def __init__(self, brand, model, doors):
        super().__init__(brand, model)

        if not isinstance(doors, int):
            raise TypeError("Jumlah pintu harus berupa angka.")

        if doors <= 0:
            raise ValueError("Jumlah pintu harus lebih dari 0.")

        self.doors = doors

    def honk(self):
        print("Beep! Beep!")