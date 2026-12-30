
from engineering import (
    concrete_volume,
    rebar_weight,
    rectangle_area
)


def main():
    print("\n=== CIVIL ENGINEERING TOOLKIT ===")
    print("1. Concrete Volume")
    print("2. Rebar Weight")
    print("3. Rectangle Area")

    choice = input("\nSelect an option: ")

    try:
        if choice == "1":
            l = float(input("Length (m): "))
            w = float(input("Width (m): "))
            h = float(input("Height (m): "))
            print(f"Volume: {concrete_volume(l,w,h):.3f} m3")

        elif choice == "2":
            d = float(input("Diameter (mm): "))
            l = float(input("Length (m): "))
            print(f"Weight: {rebar_weight(d,l):.3f} kg")

        elif choice == "3":
            l = float(input("Length (m): "))
            w = float(input("Width (m): "))
            print(f"Area: {rectangle_area(l,w):.3f} m2")

        else:
            print("Invalid option")

    except ValueError as error:
        print(f"Error: {error}")


if __name__ == "__main__":
    main()
