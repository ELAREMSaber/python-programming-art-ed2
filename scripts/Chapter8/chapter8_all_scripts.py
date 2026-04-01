"""
Chapter 8 - Course Scripts

Extracted from chapitre8.tex.
This file contains the main Python scripts from the chapter.
Exercise statement snippets that depend on undefined classes have been omitted.
Examples intended to raise an error are wrapped in try/except so the file can run from start to finish.
"""


# ==============================================================================
# Script 1: lst:classDef
# Source line: 142
# Caption: Basic class definition
# ==============================================================================
class ClassName:
    pass


# ==============================================================================
# Script 2: lst:objectCreation
# Source line: 154
# Caption: Creating an object
# ==============================================================================
object_name = ClassName()


# ==============================================================================
# Script 3: lst:manualAttr
# Source line: 162
# Caption: Manually adding attributes
# ==============================================================================
class Vehicle:
    pass

car = Vehicle()
car.make = 'Toyota'
car.model = 'Corolla'
car.year = 2021


# ==============================================================================
# Script 4: lst:constructor
# Source line: 181
# Caption: Using a constructor
# ==============================================================================
class Vehicle:
    def __init__(self, make, model, year):
        self.make = make
        self.model = model
        self.year = year

car = Vehicle('Toyota', 'Corolla', 2021)


# ==============================================================================
# Script 5: lst:obj_namespace
# Source line: 195
# Caption: Inspecting object attributes
# ==============================================================================
print(car.__dict__)
# {'make': 'Toyota', 'model': 'Corolla', 'year': 2021}

print(vars(car))
# {'make': 'Toyota', 'model': 'Corolla', 'year': 2021}


# ==============================================================================
# Script 6: lst:self
# Source line: 212
# Caption: Understanding \_\_init\_\_ and  self
# ==============================================================================
class Vehicle:
    def __init__(self, make, model, year):
        self.make = make
        self.model = model
        self.year = year

car = Vehicle('Toyota', 'Corolla', 2021)


# ==============================================================================
# Script 7: lst:class_instance_variables
# Source line: 245
# Caption: Class variable and instance variable
# ==============================================================================
class Dog:
    species = 'Canis familiaris'  # Class variable

    def __init__(self, name):
        self.name = name  # Instance variable


# ==============================================================================
# Script 8: lst:class_instance_example
# Source line: 258
# Caption: Shared class data and individual instance data
# ==============================================================================
fido = Dog('Fido')
buddy = Dog('Buddy')

print(fido.species)   # Canis familiaris
print(buddy.species)  # Canis familiaris

print(fido.name)      # Fido
print(buddy.name)     # Buddy


# ==============================================================================
# Script 9: lst:instance_method
# Source line: 276
# Caption: Instance method example
# ==============================================================================
class Dog:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def describe(self):
        return f'{self.name} is {self.age} years old'

my_dog = Dog('Rex', 5)
print(my_dog.describe())  # Rex is 5 years old


# ==============================================================================
# Script 10: lst:class_method
# Source line: 300
# Caption: Class method example
# ==============================================================================
class StoryBook:
    stories = 0

    @classmethod
    def add_story(cls):
        cls.stories += 1
        noun = 'story' if cls.stories == 1 else 'stories'
        print(f'Now we have {cls.stories} {noun}!')

StoryBook.add_story()  # Now we have 1 story!
StoryBook.add_story()  # Now we have 2 stories!


# ==============================================================================
# Script 11: lst:static_method
# Source line: 318
# Caption: Static method example
# ==============================================================================
class AdventureGame:
    @staticmethod
    def check_eligibility(age):
        return age >= 13

print(AdventureGame.check_eligibility(15))  # True
print(AdventureGame.check_eligibility(10))  # False


# ==============================================================================
# Script 12: lst:public_attributes
# Source line: 383
# Caption: Public attributes and methods
# ==============================================================================
class Student:
    def __init__(self, name, grade):
        self.name = name
        self.grade = grade

    def display_info(self):
        return f'{self.name}: {self.grade}'

student1 = Student('Alice', 18)
print(student1.name)            # Alice
print(student1.display_info())  # Alice: 18


# ==============================================================================
# Script 13: lst:protected_attribute
# Source line: 407
# Caption: Protected attribute by convention
# ==============================================================================
class BankAccount:
    def __init__(self, owner, balance):
        self.owner = owner
        self._balance = balance

    def deposit(self, amount):
        if amount > 0:
            self._balance += amount

account = BankAccount('David', 1000)
print(account._balance)  # 1000


# ==============================================================================
# Script 14: lst:private_attribute
# Source line: 429
# Caption: Private attribute and name mangling
# ==============================================================================
class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.__salary = salary

    def display_salary(self):
        return self.__salary

emp = Employee('Emma', 3500)
print(emp.display_salary())  # 3500


# ==============================================================================
# Script 15: lst:private_access_error
# Source line: 444
# Caption: Attempted direct access to a mangled name
# ==============================================================================
try:
    print(emp.__salary)
    # AttributeError: 'Employee' object has no attribute '__salary'
except AttributeError as exc:
    print(f'Expected AttributeError: {exc}')


# ==============================================================================
# Script 16: lst:mangled_name_access
# Source line: 451
# Caption: Access through the mangled name
# ==============================================================================
print(emp._Employee__salary)  # 3500


# ==============================================================================
# Script 17: lst:getter_setter
# Source line: 463
# Caption: Encapsulation through controlled access methods
# ==============================================================================
class BankAccount:
    def __init__(self, owner, balance):
        self.owner = owner
        self._balance = balance

    def deposit(self, amount):
        if amount > 0:
            self._balance += amount

    def withdraw(self, amount):
        if 0 < amount <= self._balance:
            self._balance -= amount

    def get_balance(self):
        return self._balance

account = BankAccount('David', 1000)
account.deposit(500)
account.withdraw(300)
print(account.get_balance())  # 1200


# ==============================================================================
# Script 18: lst:property_example
# Source line: 493
# Caption: Using  @property
# ==============================================================================
class Temperature:
    def __init__(self, celsius):
        self.celsius = celsius

    @property
    def celsius(self):
        return self._celsius

    @celsius.setter
    def celsius(self, value):
        if value < -273.15:
            raise ValueError('Temperature cannot be below absolute zero.')
        self._celsius = value

temp = Temperature(25)
print(temp.celsius)  # 25

temp.celsius = 30
print(temp.celsius)  # 30


# ==============================================================================
# Script 19: lst:base_class_animal
# Source line: 545
# Caption: Base class example
# ==============================================================================
class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        return f'{self.name} makes a sound.'


# ==============================================================================
# Script 20: lst:subclass_dog
# Source line: 556
# Caption: Defining a subclass
# ==============================================================================
class Dog(Animal):
    def speak(self):
        return f'{self.name} says Woof!'


# ==============================================================================
# Script 21: lst:dog_inheritance_example
# Source line: 564
# Caption: Creating an instance of a subclass
# ==============================================================================
dog = Dog('Rex')
print(dog.speak())  # Rex says Woof!


# ==============================================================================
# Script 22: lst:overriding_cat
# Source line: 576
# Caption: Overriding an inherited method
# ==============================================================================
class Cat(Animal):
    def speak(self):
        return f'{self.name} says Meow!'


# ==============================================================================
# Script 23: lst:cat_inheritance_example
# Source line: 582
# Caption: Using the overridden method
# ==============================================================================
cat = Cat('Whiskers')
print(cat.speak())  # Whiskers says Meow!


# ==============================================================================
# Script 24: lst:super_bird
# Source line: 594
# Caption: Using  super() in a subclass
# ==============================================================================
class Bird(Animal):
    def __init__(self, name, can_fly):
        super().__init__(name)
        self.can_fly = can_fly


# ==============================================================================
# Script 25: lst:bird_example
# Source line: 601
# Caption: Creating an instance with inherited initialization
# ==============================================================================
parrot = Bird('Polly', True)
print(parrot.name)     # Polly
print(parrot.can_fly)  # True


# ==============================================================================
# Script 26: lst:multiple_inheritance
# Source line: 614
# Caption: Multiple inheritance example
# ==============================================================================
class FlyingAnimal(Animal):
    def fly(self):
        return f'{self.name} is flying.'

class Fish(Animal):
    def swim(self):
        return f'{self.name} is swimming.'

class FlyingFish(FlyingAnimal, Fish):
    pass


# ==============================================================================
# Script 27: lst:flyingfish_example
# Source line: 627
# Caption: Using a class with multiple inheritance
# ==============================================================================
flying_fish = FlyingFish('Gliding Gilly')
print(flying_fish.fly())   # Gliding Gilly is flying.
print(flying_fish.swim())  # Gliding Gilly is swimming.


# ==============================================================================
# Script 28: lst:mro_example
# Source line: 643
# Caption: Example illustrating the MRO
# ==============================================================================
class BaseClass:
    def method(self):
        return 'BaseClass method called'

class LeftSubClass(BaseClass):
    def method(self):
        return 'LeftSubClass method called'

class RightSubClass(BaseClass):
    def method(self):
        return 'RightSubClass method called'

class SubClass(LeftSubClass, RightSubClass):
    pass


# ==============================================================================
# Script 29: lst:mro_call
# Source line: 660
# Caption: Calling a method in a multiple inheritance hierarchy
# ==============================================================================
subclass_instance = SubClass()
print(subclass_instance.method())  # LeftSubClass method called


# ==============================================================================
# Script 30: lst:mro_inspect
# Source line: 669
# Caption: Inspecting the method resolution order
# ==============================================================================
print(SubClass.__mro__)


# ==============================================================================
# Script 31: lst:polymorphism_overriding
# Source line: 699
# Caption: Polymorphism through method overriding
# ==============================================================================
class Animal:
    def speak(self):
        return 'This animal makes a sound.'

class Dog(Animal):
    def speak(self):
        return 'Woof!'

class Cat(Animal):
    def speak(self):
        return 'Meow!'


# ==============================================================================
# Script 32: lst:polymorphism_animals
# Source line: 713
# Caption: Using overridden methods polymorphically
# ==============================================================================
animals = [Dog(), Cat()]

for animal in animals:
    print(animal.speak())


# ==============================================================================
# Script 33: lst:common_interface
# Source line: 732
# Caption: Common interface across different classes
# ==============================================================================
class Car:
    def move(self):
        return 'The car is driving.'

class Boat:
    def move(self):
        return 'The boat is sailing.'

class Plane:
    def move(self):
        return 'The plane is flying.'


# ==============================================================================
# Script 34: lst:common_interface_usage
# Source line: 746
# Caption: Using a common interface
# ==============================================================================
vehicles = [Car(), Boat(), Plane()]

for vehicle in vehicles:
    print(vehicle.move())


# ==============================================================================
# Script 35: lst:duck_typing
# Source line: 766
# Caption: Polymorphism without inheritance
# ==============================================================================
class Bird:
    def action(self):
        return 'The bird is flying.'

class Fish:
    def action(self):
        return 'The fish is swimming.'

def describe_action(animal):
    print(animal.action())

describe_action(Bird())
describe_action(Fish())


# ==============================================================================
# Script 36: lst:default_args_overloading
# Source line: 796
# Caption: Using default arguments instead of traditional method overloading
# ==============================================================================
class Shape:
    def area(self, x, y=None):
        if y is None:
            return x * x
        return x * y

shape = Shape()
print(shape.area(5))     # 25
print(shape.area(5, 4))  # 20


# ==============================================================================
# Script 37: lst:abstraction_principle
# Source line: 862
# Caption: Abstraction as a design principle
# ==============================================================================
class Payment:
    def process(self):
        raise NotImplementedError('Subclasses must implement process().')

class CreditCardPayment(Payment):
    def process(self):
        return 'Processing credit card payment.'

class PayPalPayment(Payment):
    def process(self):
        return 'Processing PayPal payment.'


# ==============================================================================
# Script 38: lst:abc_example
# Source line: 889
# Caption: Defining an abstract base class
# ==============================================================================
from abc import ABC, abstractmethod

class Payment(ABC):
    @abstractmethod
    def process(self):
        pass


# ==============================================================================
# Script 39: lst:concrete_payment_classes
# Source line: 905
# Caption: Concrete subclasses of an abstract base class
# ==============================================================================
class CreditCardPayment(Payment):
    def process(self):
        return 'Processing credit card payment.'

class PayPalPayment(Payment):
    def process(self):
        return 'Processing PayPal payment.'


# ==============================================================================
# Script 40: lst:using_concrete_subclasses
# Source line: 915
# Caption: Using concrete subclasses
# ==============================================================================
payment1 = CreditCardPayment()
payment2 = PayPalPayment()

print(payment1.process())  # Processing credit card payment.
print(payment2.process())  # Processing PayPal payment.


# ==============================================================================
# Script 41: lst:instantiate_abstract_class
# Source line: 937
# Caption: Attempting to instantiate an abstract class
# ==============================================================================
try:
    payment = Payment()
except TypeError as exc:
    print(f'Expected TypeError: {exc}')


# ==============================================================================
# Script 42: lst:abstraction_polymorphism
# Source line: 947
# Caption: Abstraction combined with polymorphism
# ==============================================================================
payments = [CreditCardPayment(), PayPalPayment()]

for payment in payments:
    print(payment.process())


# ==============================================================================
# Script 43: lst:special_init
# Source line: 1014
# Caption: Initializing an object with \_\_init\_\_
# ==============================================================================
class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author

book = Book('1984', 'George Orwell')
print(book.title)   # 1984
print(book.author)  # George Orwell


# ==============================================================================
# Script 44: lst:str_repr_example
# Source line: 1038
# Caption: Defining \_\_str\_\_ and \_\_repr\_\_
# ==============================================================================
class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author

    def __str__(self):
        return f'{self.title} by {self.author}'

    def __repr__(self):
        return f'Book({self.title!r}, {self.author!r})'

book = Book('1984', 'George Orwell')

print(book)        # 1984 by George Orwell
print(repr(book))  # Book('1984', 'George Orwell')


# ==============================================================================
# Script 45: lst:add_operator_overloading
# Source line: 1064
# Caption: Overloading the  + operator with \_\_add\_\_
# ==============================================================================
class Vector:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __add__(self, other):
        return Vector(self.x + other.x, self.y + other.y)

    def __str__(self):
        return f'({self.x}, {self.y})'

v1 = Vector(2, 3)
v2 = Vector(4, 5)
v3 = v1 + v2

print(v3)  # (6, 8)


# ==============================================================================
# Script 46: lst:container_special_methods
# Source line: 1091
# Caption: Using \_\_len\_\_ and \_\_getitem\_\_
# ==============================================================================
class NumberList:
    def __init__(self, numbers):
        self.numbers = numbers

    def __len__(self):
        return len(self.numbers)

    def __getitem__(self, index):
        return self.numbers[index]

values = NumberList([10, 20, 30, 40])

print(len(values))  # 4
print(values[1])    # 20


# ==============================================================================
# Script 47: lst:project_car_class
# Source line: 1147
# Caption: A simple  Car class
# ==============================================================================
class Car:
    def __init__(self, make, model, year):
        self.make = make
        self.model = model
        self.year = year

    def get_descriptive_name(self):
        return f'{self.year} {self.make} {self.model}'


# ==============================================================================
# Script 48: lst:project_electric_car
# Source line: 1167
# Caption: A subclass extending  Car
# ==============================================================================
class ElectricCar(Car):
    def __init__(self, make, model, year, battery_size):
        super().__init__(make, model, year)
        self.battery_size = battery_size

    def describe_battery(self):
        return f'This car has a {self.battery_size}-kWh battery.'


# ==============================================================================
# Script 49: lst:project_polymorphism_car
# Source line: 1184
# Caption: Polymorphism through method overriding
# ==============================================================================
class ElectricCar(Car):
    def get_descriptive_name(self):
        return super().get_descriptive_name() + ' (EV)'


# ==============================================================================
# Script 50: lst:project_book_class
# Source line: 1217
# Caption: The  Book class
# ==============================================================================
class Book:
    def __init__(self, title, author, isbn):
        self.title = title
        self.author = author
        self.isbn = isbn
        self.is_checked_out = False

    def check_out(self):
        self.is_checked_out = True

    def return_book(self):
        self.is_checked_out = False

    def __str__(self):
        return f'{self.title} by {self.author}'


# ==============================================================================
# Script 51: lst:project_patron_class
# Source line: 1239
# Caption: The  Patron class
# ==============================================================================
class Patron:
    def __init__(self, name):
        self.name = name
        self.books_checked_out = []

    def check_out_book(self, book):
        if not book.is_checked_out:
            self.books_checked_out.append(book)
            book.check_out()
        else:
            print(f'{book.title} is already checked out.')

    def return_book(self, book):
        self.books_checked_out.remove(book)
        book.return_book()

    def __str__(self):
        return self.name


# ==============================================================================
# Script 52: lst:project_librarian_class
# Source line: 1264
# Caption: The  Librarian class
# ==============================================================================
class Librarian:
    def __init__(self, name):
        self.name = name
        self.books = []
        self.patrons = []

    def add_book(self, book):
        self.books.append(book)

    def register_patron(self, patron):
        self.patrons.append(patron)


# ==============================================================================
# Script 53: lst:project_student_class
# Source line: 1304
# Caption: The  Student class
# ==============================================================================
class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age
        self.enrolled_courses = []

    def enroll_in_course(self, course):
        if course not in self.enrolled_courses:
            self.enrolled_courses.append(course)

    def __str__(self):
        return f'Student: {self.name}, Age: {self.age}'


# ==============================================================================
# Script 54: lst:project_teacher_class
# Source line: 1323
# Caption: The  Teacher class
# ==============================================================================
class Teacher:
    def __init__(self, name, subject):
        self.name = name
        self.subject = subject
        self.courses_taught = []

    def assign_course(self, course):
        self.courses_taught.append(course)

    def __str__(self):
        return f'Teacher: {self.name}, Subject: {self.subject}'


# ==============================================================================
# Script 55: lst:project_course_class
# Source line: 1341
# Caption: The  Course class
# ==============================================================================
class Course:
    def __init__(self, name, teacher):
        self.name = name
        self.teacher = teacher
        self.enrolled_students = []

    def enroll_student(self, student):
        if student not in self.enrolled_students:
            self.enrolled_students.append(student)

    def __str__(self):
        return f'Course: {self.name}, Taught by: {self.teacher.name}'


# ==============================================================================
# Script 56: lst:project_grade_class
# Source line: 1360
# Caption: The  Grade class
# ==============================================================================
class Grade:
    def __init__(self, student, course, grade):
        self.student = student
        self.course = course
        self.grade = grade

    def __str__(self):
        return f"{self.student.name}'s grade in {self.course.name}: {self.grade}"


# ==============================================================================
# Script 57: lst:project_product_class
# Source line: 1397
# Caption: The  Product class
# ==============================================================================
class Product:
    def __init__(self, name, price, quantity):
        self.name = name
        self.price = price
        self.quantity = quantity

    def update_stock(self, amount):
        self.quantity += amount

    def __str__(self):
        return f'{self.name} - ${self.price}, Quantity: {self.quantity}'


# ==============================================================================
# Script 58: lst:project_customer_class
# Source line: 1415
# Caption: The  Customer class
# ==============================================================================
class Customer:
    def __init__(self, name):
        self.name = name
        self.orders = []

    def place_order(self, order):
        self.orders.append(order)

    def __str__(self):
        return f'Customer: {self.name}'


# ==============================================================================
# Script 59: lst:project_order_class
# Source line: 1432
# Caption: The  Order class
# ==============================================================================
class Order:
    def __init__(self, customer):
        self.customer = customer
        self.products = {}

    def add_product(self, product, quantity):
        if product.quantity >= quantity:
            current_quantity = self.products.get(product, 0)
            self.products[product] = current_quantity + quantity
            product.update_stock(-quantity)
        else:
            print(f'Not enough stock for {product.name}')

    def __str__(self):
        order_details = f'Order for {self.customer.name}:\n'
        for product, quantity in self.products.items():
            order_details += f'{product.name} - Quantity: {quantity}\n'
        return order_details


# ==============================================================================
# Script 60: lst:pitfall_class_instance
# Source line: 1476
# Caption: Confusing class variables and instance variables
# ==============================================================================
class Student:
    school = 'Central High School'  # Class variable

    def __init__(self, name):
        self.name = name  # Instance variable


# ==============================================================================
# Script 61: lst:mutable_class_variable
# Source line: 1490
# Caption: A mutable class variable used incorrectly
# ==============================================================================
class Student:
    grades = []  # Shared by all instances

    def __init__(self, name):
        self.name = name


# ==============================================================================
# Script 62: lst:self_pitfall
# Source line: 1504
# Caption: Incorrect use of  self
# ==============================================================================
class Book:
    def __init__(title, author):
        title = title
        author = author


# ==============================================================================
# Script 63: lst:self_correct
# Source line: 1513
# Caption: Correct use of  self
# ==============================================================================
class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author


# ==============================================================================
# Script 64: lst:good_init_practice
# Source line: 1546
# Caption: Explicit instance initialization
# ==============================================================================
class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age


# ==============================================================================
# Script 65: lst:test_class_example
# Source line: 1575
# Caption: Testing a class with a simple example
# ==============================================================================
class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

rectangle = Rectangle(4, 7)
print(rectangle.area())  # 20
