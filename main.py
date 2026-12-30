
import math

def concrete_volume():
    length = float(input("Length (m): "))
    width = float(input("Width (m): "))
    height = float(input("Height (m): "))

    volume = length * width * height
    print(f"Concrete volume: {volume:.3f} m3")


def rebar_weight():
    diameter = float(input("Rebar diameter (mm): "))
    length = float(input("Rebar length (m): "))

    weight = (diameter ** 2 / 162) * length
    print(f"Rebar weight: {weight:.3f} kg")


def rectangle_area():
    length = float(input("Length (m): "))
    width = float(input("Width (m): "))

    area = length * width
    print(f"Area: {area:.3f} m2")


def main():
    print("CIVIL ENGINEERING TOOLKIT")
    print("1. Concrete Volume")
    print("2. Rebar Weight")
    print("3. Rectangle Area")

    choice = input("Select an option: ")

    if choice == "1":
        concrete_volume()
    elif choice == "2":
        rebar_weight()
    elif choice == "3":
        rectangle_area()
    else:
        print("Invalid option")


if __name__ == "__main__":
    main()
