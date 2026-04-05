import math

# коло
class Circle:
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        # Формула: пі * радіус в квадраті
        return math.pi * (self.radius ** 2)

    def perimetr(self):
        return 2 * math.pi * self.radius

#ПРЯМОКУТНИК
class Rectangle:
    def __init__(self, a, b):
        self.a = a
        self.b = b

    def area(self):
        return self.a * self.b

    def perimetr(self):
        return 2 * (self.a + self.b)

#трикутник
class Triangle:
    def __init__(self, a, b, c):
        self.a = a
        self.b = b
        self.c = c

    def area(self):
        #формула герона
        p = (self.a + self.b + self.c) / 2
        res = math.sqrt(p * (p - self.a) * (p - self.b) * (p - self.c)) #площадь
        return res

    def perimetr(self):
        return self.a + self.b + self.c




while True:
    print("\n---геометричний калукулятор---")
    print("1. Коло")
    print("2. Прямокутник")
    print("3. Трикутник")
    print("4. Вихід")
    
    choice = input("Оберіть фігуру: ")

    if choice == "1":
        r = float(input("Введіть радіус: "))
        c = Circle(r)
        print("Площадь: " + str(round(c.area(), 2)))
        print("Периметр: " + str(round(c.perimetr(), 2)))

    elif choice == "2":
        w = float(input("Ширина: "))
        h = float(input("Висота: "))
        rect = Rectangle(w, h)
        print("Площа: " + str(rect.area()))
        print("Периметр: " + str(rect.perimetr()))

    elif choice == "3":
        s1 = float(input("Сторона 1: "))
        s2 = float(input("Сторона 2: "))
        s3 = float(input("Сторона 3: "))
        if s1 + s2 > s3 and s1 + s3 > s2 and s2 + s3 > s1: #проверка
            tri = Triangle(s1, s2, s3)
            print("Площа: " + str(round(tri.area(), 2)))
            print("Периметр: " + str(tri.perimetr()))
        else:
            print("Помилка Такий трикутник не існує.")

    elif choice == "4":
        print("Завершення роботи")
        break
    else:
        print("Невірний вибір")