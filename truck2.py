from vehicle import Vehicle
class Truck(Vehicle):
    def __init__(self, brand, model, load_capacity):
        super().__init__(brand, model)

        if not isinstance(load_capacity, (int, float)):
            raise TypeError("Kapasitas harus berupa angka.")

        if load_capacity <= 0:
            raise ValueError("Kapasitas harus lebih dari 0.")

        self.load_capacity = load_capacity

    def load(self, weight):
        if weight > self.load_capacity:
            raise Exception("Muatan melebihi kapasitas maksimal.")

        print(f"Loaded {weight} kg.")