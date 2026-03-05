from car import Car
from truck2 import Truck

def main():
    try:
        my_car = Car("Toyota", "Corolla", 4)
        my_car.honk()
        my_car.drive()

        my_truck = Truck("Ford", "F-150", 1000)
        my_truck.load(500)  # normal
        my_truck.load(1200) # akan error

    except Exception as e:
        print("Terjadi error:", e)

if __name__ == "__main__":
    main()