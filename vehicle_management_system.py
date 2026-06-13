from typing import List, Optional

# -----------------------------
# Base Class (Inheritance)
# -----------------------------
class Vehicle:
    def __init__(self, registration, make, model, year, mileage):
        self.registration = registration
        self.make = make
        self.model = model
        self.year = year

        # Encapsulation
        self.__mileage = mileage

        self.status = "Available"

    def get_mileage(self):
        return self.__mileage

    def set_mileage(self, mileage):
        if mileage >= 0:
            self.__mileage = mileage

    # Polymorphism
    def display(self):
        return (
            f"{self.registration} | {self.make} {self.model} "
            f"| Year: {self.year} | Mileage: {self.__mileage}"
        )


# -----------------------------
# Derived Class 1
# -----------------------------
class Car(Vehicle):
    def __init__(self, registration, make, model, year, mileage, seats):
        super().__init__(registration, make, model, year, mileage)
        self.seats = seats

    # Method Overriding (Polymorphism)
    def display(self):
        return (
            f"[CAR] {self.registration} | {self.make} {self.model}"
            f" | Seats: {self.seats}"
            f" | Mileage: {self.get_mileage()}"
            f" | Status: {self.status}"
        )


# -----------------------------
# Derived Class 2
# -----------------------------
class Truck(Vehicle):
    def __init__(self, registration, make, model, year, mileage, capacity):
        super().__init__(registration, make, model, year, mileage)
        self.capacity = capacity

    # Method Overriding (Polymorphism)
    def display(self):
        return (
            f"[TRUCK] {self.registration} | {self.make} {self.model}"
            f" | Capacity: {self.capacity} Tons"
            f" | Mileage: {self.get_mileage()}"
            f" | Status: {self.status}"
        )


# -----------------------------
# Vehicle Manager
# -----------------------------
class VehicleManager:
    def __init__(self):
        self.vehicles: List[Vehicle] = []

    def add_vehicle(self, vehicle):
        if self.get_vehicle(vehicle.registration):
            return False

        self.vehicles.append(vehicle)
        return True

    def remove_vehicle(self, registration):
        vehicle = self.get_vehicle(registration)

        if vehicle:
            self.vehicles.remove(vehicle)
            return True

        return False

    def get_vehicle(self, registration) -> Optional[Vehicle]:
        for vehicle in self.vehicles:
            if vehicle.registration.upper() == registration.upper():
                return vehicle
        return None

    def list_vehicles(self):
        return self.vehicles

    def vehicle_count(self):
        return len(self.vehicles)


# -----------------------------
# Duck Typing
# -----------------------------
def print_vehicle_info(vehicle):
    print(vehicle.display())


# -----------------------------
# Menu
# -----------------------------
def menu():
    print("\n===== VEHICLE MANAGEMENT SYSTEM =====")
    print("1. Add Car")
    print("2. Add Truck")
    print("3. Display Vehicles")
    print("4. Remove Vehicle")
    print("5. Update Mileage")
    print("6. Exit")


# -----------------------------
# Main Program
# -----------------------------
def main():
    manager = VehicleManager()

    while True:
        menu()

        choice = input("Enter choice: ")

        if choice == "1":

            reg = input("Registration Number: ")
            make = input("Make: ")
            model = input("Model: ")
            year = int(input("Year: "))
            mileage = int(input("Mileage: "))
            seats = int(input("Number of Seats: "))

            car = Car(reg, make, model, year, mileage, seats)

            if manager.add_vehicle(car):
                print("Car added successfully.")
            else:
                print("Vehicle already exists.")

        elif choice == "2":

            reg = input("Registration Number: ")
            make = input("Make: ")
            model = input("Model: ")
            year = int(input("Year: "))
            mileage = int(input("Mileage: "))
            capacity = float(input("Capacity (tons): "))

            truck = Truck(
                reg,
                make,
                model,
                year,
                mileage,
                capacity
            )

            if manager.add_vehicle(truck):
                print("Truck added successfully.")
            else:
                print("Vehicle already exists.")

        elif choice == "3":

            if manager.vehicle_count() == 0:
                print("No vehicles found.")
            else:
                print("\nVehicle List:")
                for vehicle in manager.list_vehicles():

                    # Duck Typing
                    print_vehicle_info(vehicle)

        elif choice == "4":

            reg = input("Enter Registration Number: ")

            if manager.remove_vehicle(reg):
                print("Vehicle removed successfully.")
            else:
                print("Vehicle not found.")

        elif choice == "5":

            reg = input("Enter Registration Number: ")

            vehicle = manager.get_vehicle(reg)

            if vehicle:
                new_mileage = int(input("Enter New Mileage: "))
                vehicle.set_mileage(new_mileage)
                print("Mileage updated successfully.")
            else:
                print("Vehicle not found.")

        elif choice == "6":
            print("Thank You!")
            break

        else:
            print("Invalid Choice.")


if __name__ == "__main__":
    main()