import math

def area_triangle(base, height):
    return base * height / 2

def area_rectangle(length, width):
    return length * width

def area_square(side):
    return side ** 2

def area_circle(radius):
    return math.pi * radius ** 2

def main():
    while True:
        print("1) Triangle")
        print("2) Rectangle")
        print("3) Square")
        print("4) Circle")
        print("5) Quit")

        choice = int(input("Which shape: "))

        if choice == 1:
            base = float(input("Base: "))
            height = float(input("Height: "))
            print(f"The area is {area_triangle(base, height):g}.")

        elif choice == 2:
            length = float(input("Length: "))
            width = float(input("Width: "))
            print(f"The area is {area_rectangle(length, width):g}.")

        elif choice == 3:
            side = float(input("Side length: "))
            print(f"The area is {area_square(side):g}.")

        elif choice == 4:
            radius = float(input("Radius: "))
            print(f"The area is {area_circle(radius):g}.")

        elif choice == 5:
            print("Goodbye.")
            break

if __name__ == "__main__":
    main()
