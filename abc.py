# class Animal:
#     def speak(self):
#         return "..."


# class Dog(Animal):
#     def speak(self):
#         return "GAV-GAV"

# class Cat(Animal):
#     def speak(self):
#         return "MYAU-MYAU"

# class Person:

#     def init(self, name):
#         self.name = name

#     def introduce(self):
#         return f"Hello, my name is {self.name}."

#     def work(self):
#         return "I am working."
    
#     def relax(self):
#         return "I am relaxing."


# class Employee(Person):

#     def init(self, name ,position):
#         super()init(name)
#         self.position = position

#----ЗАДАНИЕЕ----

# class Animal:
#     def __init__(self, name, age, weight):
#         self._name = name
#         self._age = age
#         self._weight = weight

#     def get_age(self):
#         return self._age

#     def set_age(self, age):
#         if age >= 0:
#             self._age = age
#         else:
#             print("Ошибка: возраст не может быть отрицательным!")

#     def get_weight(self):
#         return self._weight

#     def set_weight(self, weight):
#         if weight > 0:
#             self._weight = weight
#         else:
#             print("Ошибка: вес должен быть больше 0!")

#     def get_info(self):
#         return f"Имя: {self._name}, Возраст: {self._age}, Вес: {self._weight} кг"

#     def make_sound(self):
#         return "Животное издает звук"

# class Lion(Animal):
#     def make_sound(self):
#         return "Р-р-р!"


# class Elephant(Animal):
#     def make_sound(self):
#         return "Тру-у-у!"


# class Monkey(Animal):
#     def make_sound(self):
#         return "У-у-у-аа!"

# if __name__== "__main__":
#     lion = Lion("Симба", 5, 190)
#     elephant = Elephant("Дамбо", 10, 500)
#     monkey = Monkey("Чита", 3, 40)

#     animals = [lion, elephant, monkey]

#     for a in animals:
#         print(a.get_info())
#         print("Звук:", a.make_sound())
#         print()


#    8-НОЯБРЯ

# # self.name публичный атрибут \     свбодный доступ
# # self._name защищённый атрибут /    доступ внутри класса и подклассов
# # self.name приватный атрибут  \   доступ только внутри класса


# class Person:
#     def __init(self, name, age):
#         self.name = name          # публичный атрибут
#         self._age = age          # защищённый атрибут
#         self.ssn = "123-45-6789"  # приватный атрибут

# person = Person("Alice", 30)
# print(person.name)        # Доступ к публичному атрибуту
# print(person._age)       # Доступ к защищённому атрибуту (не рекомендуется)
# # print(person.__ssn)    # Ошибка! Доступ к приватному атрибуту запрещён



# class BankAccount:
#     def __init(self, owner, balance):
#         self.owner = owner              # публичный атрибут
#         self.balance = balance        # приватный атрибут


#     # getter (чтение значения)
#     def get_balance(self):
#         return self.__balance

#     # setter (изменение(запись) значения)
#     def set_balance(self, new_balance):
#         if new_balance >= 0:
#             self.__balance = new_balance
#         else:
#             print("Баланс не может быть отрицательным.")

# account = BankAccount("Bob", 1000)
# print(account.get_balance())

# account.set_balance(1500)
# print(account.get_balance())
# account.set_balance(-500)  # Попытка установить отрицательный баланс


#print(account._BankAccount__balance)


# @property или @property.setter - декораторы для создания геттеров и сеттеров в Python.

# class Student:
#     def __init(self, name, grade):
#         self.name = name
#         self._grade = grade

    
#     @property
#     def grade(self):
#         return self._grade

#     @grade.setter
#     def grade(self, value):
#         if 1 <= value <= 5:
#             self._grade = value
#         else:
#             print("Ошибка: оценка должна быть от 1 до 5 !")

# s = Student("Маша", 4)
# print(s.grade)

# s.grade = 5
# s.grade = 7

# print(s.grade)

# class Animal:
#     def init(self, name):
#         self.name = name

#     def speak(self):
#         return "Какой то звук"


# class Dog(Animal):
#     def speak(self):
#         return "Гав гав"

# d = Dog("Шарик")
# print(d.name)
# print(d.speak())



# class Animal:
#     def init(self, name):
#         self.name = name

#     def info(self):
#         print(f"Животное : {self.name}")


# class Cat(Animal):
#     def init(self, name, color):
#         super().init(name) 
#         self.color = color

#     def info(self):
#         super().info()
#         print(f"Цвет: {self.color}")

# cat = Cat("Мурка", "Серый")
# cat.info()


# class Animal:
#     def move(self):
#         print("Животное двигается")

# class Mammal(Animal):
#     def feed(self):
#         print("Животное кормит детеныша молоком")

# class Dog(Mammal):
#     def bark(self):
#         print("гав- гав")

# dog = Dog()
# dog.move()
# dog.feed()
# dog.bark()


# class Flyable:
#     def fly(self):
#         print("Может летать")

# class Swimmable:
#     def swim(self):
#         print("может плавать")

# class Duck(Flyable, Swimmable):
#     def sound(self):
#         print("кря-кря")

# d = Duck()
# d.fly()
# d.swim()
# d.sound()

#-----ДОМАШНАЯЯ РАБОТА-----

# class Vehicle:
#     def __init__(self, speed):
#         self.speed = speed

#     def move(self):
#         print(f"Транспорт движется со скоростью {self.speed} км/ч.")


# class Car(Vehicle):
#     def __init__(self, speed, brand):
#         super().__init__(speed)
#         self.brand = brand

#     def beep(self):
#         print(f"{self.brand} сигналит: 'Бип-бип!'")


# class Bike(Vehicle):
#     def __init__(self, speed, bike_type):
#         super().__init__(speed)
#         self.type = bike_type

#     def pedal(self):
#         print(f"Велосипед типа {self.type} едет быстрее при педалировании!")


# car = Car(120, "Toyota")
# bike = Bike(25, "Горный")

# car.move()
# car.beep()

# bike.move()
# bike.pedal()

# class Employee:
#     def __init__(self, name, salary):
#         self.name = name
#         self.salary = salary

#     def info(self):
#         print(f"Сотрудник: {self.name}, оклад: {self.salary} руб.")


# class Manager(Employee):
#     def add_bonus(self, amount):
#         self.salary += amount
#         print(f"{self.name} получил бонус {amount} руб. Новый оклад: {self.salary} руб.")


# class Director(Manager):
#     def fire_employee(self):
#         print("Сотрудник уволен.")

#----10-НОЯБРЯ----
  
# class Animal:
#     def make_sounds(self):
#         print("Животные издает звук")

# class Dog(Animal):
#     def make_sounds(self):
#         print("гав-гав")

# class Cat(Animal):
#      def make_sounds(self):
#         print("мяу-мяу")

# animals = [Dog(), Cat(), Animal()]

# for a in animals:
#     a.make_sounds()

# override это переопределение метода создает метод с тем же именем что и у родителя но с новым поведениям


# class Bird:

#     def move(self):
#         print("Птица движется")

# class Duck(Bird):
    
#     def move(self):
#         super().move()  # вызываем поведение родителя
#         print("... и плывет по воде")


# duck = Duck()
# duck.move()


# class Cat:
#     def sound(self):
#         print("meow")

# class Dog:
#     def sound(self):
#         print("gaw")

# def animal_sound(animal):
#     animal.sound()

# cat = Cat()
# dog = Dog()

# animal_sound(cat)
# animal_sound(dog)


# print(len("python"))
# print(len([1,2,3]))
# print(len({"a": 1}))

#---ЗАДАНИЕЕ ---

# class Bird:
#     def make_sound(self):
#         return "Чирик"

# class Crow(Bird):
#     def make_sound(self):
#         return "Кар-кар!"

# class Owl(Bird):
#     def make_sound(self):
#         return "Ух-ух!"


# birds = [Bird(), Crow(), Owl()]

# for bird in birds:
#     print(bird.make_sound()

# class Printer:
#     def print_doc(self):
#         print("Печатает документ")

# class Printer:
#     def print_doc(self):
#         print("Печатает документ")

# class Scanner:
#     def print_doc(self):
#         print("Печатает скан")


# def office_device(device):
#     device.print_doc()


# printer = Printer()
# scanner = Scanner()

# office_device(printer)
# office_device(scanner)


#----11-НОЯБРЯ----

# class CoffeeMashine:
#     def make_coffee(self):
#         self.boil_water()
#         self.__brew_coffee()
#         self.__pour_into_cup()
#         print("кофе готов!")

#     def __boil_water(self):
#         print("Кипятим воду...")

#     def __brew_coffee(self):
#         print("Завариваем кофе...")

#     def __pour_into_cup(self):
#         print("Наливаем кофе")


# machine = CoffeeMashine()
# machine.make_coffee()


# from abc import ABC, abstractmethod

# class Shape(ABC):
#     @abstractmethod
#     def area(self):
#         pass 

#     @abstractmethod
#     def perimeter(self):
#         pass

# class Restangle(Shape):
#     def __init(self, a, b):
#         self.a = a
#         self.b = b

#     def area(self):
#         return self.a * self.b

#     def perimeter(self):
#         return 2 * (self.a + self.b)

# class Circle(Shape):
#     def init(self, r):
#         self.r = r

#     def area(self):
#         return 3.14 * self.r **2

#     def perimeter(self):
#         return 2 * 3.14 * self.r

# shapes = [Restangle(3,4), Circle(5)]

# for s in shapes:
#     print(f"Площадь: {s.area()} , Периметр: {s.perimeter()}")



# class Printable(ABC):
#     @abstractmethod
#     def print_info(self):
#         pass


# class Book(Printable):
#     def init(self, title):
#         self.title = title

#     def print_info(self):
#         print(f"Книга; {self.title}")

# class Magazine(Printable):
#     def init(self, title):
#         self.title = title

#     def print_info(self):
#         print(f"Журнал : {self.title}")

# items = [Book("1898"), Magazine("Forbes")]

# for item in items:
#     item.print_info()

# ----ЗАДАНИЕ----

# from abc import ABC, abstractmethod

# class Payment(ABC):
#     @abstractmethod
#     def pay(self, amount):
#         pass

# class CardPayment(Payment):
#     def pay(self, amount):
#         print(f"Оплата картой на сумму {amount}")

# class CashPayment(Payment):
#     def pay(self, amount):
#         print(f"Оплата наличными на сумму {amount}")

# class CryptoPayment(Payment):
#     def pay(self, amount):
#         print(f"Оплата криптовалютой на сумму {amount}")

# payments = [
#     CardPayment(),
#     CashPayment(),
#     CryptoPayment()
#                     ]
# for payment in payments:
#     payment.pay(1500)

from abc import ABC, abstractmethod

class Device(ABC):
    @abstractmethod
    def turn_on(self):
        pass

    @abstractmethod
    def turn_off(self):
        pass

class TV(Device):
    def turn_on(self):
        print("Телевизор включен.")
    def turn_off(self):
        print("Телевизор выключен.")

class Phone(Device):
    def turn_on(self):
        print("Телефон включен.")
    def turn_off(self):
        print("Телефон выключен.")

class Laptop(Device):
    def turn_on(self):
        print("Ноутбук включен.")
    def turn_off(self):
        print("Ноутбук выключен.")

devices = [TV(), Phone(), Laptop()]

for device in devices:
    device.turn_on()