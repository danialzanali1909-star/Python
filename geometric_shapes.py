import math

# کلاس والد
class GeometricShape:

    def area(self):
        pass

    def perimeter(self):
        pass

    def display(self):
        pass


# کلاس مربع
class Square(GeometricShape):

    def __init__(self, side):
        self.side = side

    def area(self):
        return self.side ** 2

    def perimeter(self):
        return 4 * self.side

    def display(self):
        for i in range(self.side):
            print("* " * self.side)


# کلاس دایره
class Circle(GeometricShape):

    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return math.pi * self.radius ** 2

    def perimeter(self):
        return 2 * math.pi * self.radius

    def display(self):
        for y in range(-self.radius, self.radius + 1):
            for x in range(-self.radius, self.radius + 1):
                if x * x + y * y <= self.radius * self.radius:
                    print("*", end=" ")
                else:
                    print(" ", end=" ")
            print()


# کلاس مثلث متساوی‌الاضلاع
class Triangle(GeometricShape):

    def __init__(self, side):
        self.side = side

    def area(self):
        return (math.sqrt(3) / 4) * self.side ** 2

    def perimeter(self):
        return 3 * self.side

    def display(self):
        for i in range(1, self.side + 1):
            print("* " * i)


# دریافت ورودی از کاربر
print("1. Square")
print("2. Circle")
print("3. Triangle")

try:
    choice = int(input("Choose a shape: "))

    if choice == 1:
        side = int(input("Enter side: "))
        if side <= 0:
            raise ValueError("The side must be positive.")
        shape = Square(side)

    elif choice == 2:
        radius = int(input("Enter radius: "))
        if radius <= 0:
            raise ValueError("The radius must be positive.")
        shape = Circle(radius)

    elif choice == 3:
        side = int(input("Enter side: "))
        if side <= 0:
            raise ValueError("The side must be positive.")
        shape = Triangle(side)

    else:
        print("Invalid choice")
        raise SystemExit

    # نمایش شکل و محاسبه مساحت و محیط
    print("\nShape:")
    shape.display()

    print("Area:", round(shape.area(), 2))
    print("Perimeter:", round(shape.perimeter(), 2))

except ValueError as error:
    print("Invalid input:", error)
