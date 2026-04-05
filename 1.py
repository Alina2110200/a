class Student:
    def __init__(self, name, surname, age):
        self.name = name
        self.surname = surname
        self.age = age
        self.grades = []

    def __str__(self):
        return self.name + " " + self.surname + " (" + str(self.age) + " років)"

    def show_grades(self):
        if len(self.grades) == 0:
            print("Оцінок ще немає.")
        else:
            print("Оцінки: " + str(self.grades))

    def add_grade(self, grade):
        self.grades.append(grade)
        print("Оцінку " + str(grade) + " додано")

class Car:
    def __init__(self, brand, model, speed, year):
        self.brand = brand
        self.model = model
        self.speed = speed
        self.year = year

    def __str__(self):
        return self.brand + " " + self.model + " (" + str(self.year) + ")"

    def show_info(self):
        print("---Інформація про авто---")
        print("Бренд: " + self.brand)
        print("Модель: " + self.model)
        print("Швидкість: " + str(self.speed) + " км/год")
        print("Рік випуску: " + str(self.year))

my_student = Student("Влад", "Іванов", 19)
my_car = Car("Toyota", "Camry", 220, 2020)

while True:
    print("\n--- ГОЛОВНЕ МЕНЮ ---")
    print("1. Показати студента")
    print("2. Додати оцінку студенту")
    print("3. Показати оцінки студента")
    print("4. Показати інформацію про авто")
    print("5. Вихід")
    
    choice = input("Ваш вибір: ")

    if choice == "1":
        print(my_student)
    elif choice == "2":
        new_grade = int(input("Введіть оцінку: "))
        my_student.add_grade(new_grade)
    elif choice == "3":
        my_student.show_grades()
    elif choice == "4":
        my_car.show_info()
    elif choice == "5":
        print("Бувай")
        break
    else:
        print("Помилка! Оберіть пункт від 1 до 5.")