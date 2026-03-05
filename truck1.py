def load(self, weight):
    if not isinstance(weight, (int, float)):
        raise TypeError("Berat muatan harus berupa angka.")
    if weight <= 0:
        raise ValueError("Berat muatan harus lebih dari 0.")
    if weight > self.load_capacity:
        raise Exception("Muatan melebihi kapasitas maksimal truk.")
    print(f"Loaded {weight} kg.")