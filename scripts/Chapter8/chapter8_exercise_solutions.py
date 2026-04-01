"""
Chapter 8 - Exercise Solutions

Extracted from chapitre8.tex.
This file contains the Python scripts used in the exercise solutions section.
"""


# ==============================================================================
# Script 1: lst:solution_book_class
# Source line: 1898
# Caption: Defining a simple  Book class
# ==============================================================================
class Book:
    def __init__(self, title, author, publication_year):
        self.title = title
        self.author = author
        self.publication_year = publication_year

    def description(self):
        return (
            f'Title: {self.title}, Author: {self.author}, '
            f'Year published: {self.publication_year}'
        )


# ==============================================================================
# Script 2: lst:solution_book_instance
# Source line: 1916
# Caption: Creating an instance of  Book
# ==============================================================================
my_book = Book('The Great Gatsby', 'F. Scott Fitzgerald', 1925)


# ==============================================================================
# Script 3: lst:solution_book_attributes
# Source line: 1922
# Caption: Printing the description of a  Book object
# ==============================================================================
print(my_book.description())


# ==============================================================================
# Script 4: lst:solution_book_age
# Source line: 1937
# Caption: Adding a method to compute the age of a book
# ==============================================================================
from datetime import date

class Book:
    def __init__(self, title, author, publication_year):
        self.title = title
        self.author = author
        self.publication_year = publication_year

    def age(self):
        current_year = date.today().year
        return current_year - self.publication_year


# ==============================================================================
# Script 5: lst:solution_book_age_usage
# Source line: 1955
# Caption: Using the  age() method
# ==============================================================================
my_book = Book('The Great Gatsby', 'F. Scott Fitzgerald', 1925)
print(f"Age of the book '{my_book.title}': {my_book.age()} years")


# ==============================================================================
# Script 6: lst:solution_circle_class
# Source line: 1970
# Caption: Defining the  Circle class
# ==============================================================================
import math

class Circle:
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return math.pi * (self.radius ** 2)

    def perimeter(self):
        return 2 * math.pi * self.radius


# ==============================================================================
# Script 7: lst:solution_circle_usage
# Source line: 1988
# Caption: Using the  Circle class
# ==============================================================================
circle_instance = Circle(5)
print(f'Area of the circle with radius 5: {circle_instance.area():.2f}')
print(f'Perimeter of the circle with radius 5: {circle_instance.perimeter():.2f}')


# ==============================================================================
# Script 8: lst:solution_student_class
# Source line: 2006
# Caption: Defining the  Student class with update methods
# ==============================================================================
class Student:
    def __init__(self, name, age, grade_level):
        self.name = name
        self.age = age
        self.grade_level = grade_level

    def increment_age(self):
        self.age += 1

    def update_grade_level(self, new_grade_level):
        self.grade_level = new_grade_level

    def __str__(self):
        return f'Name: {self.name}, Age: {self.age}, Grade level: {self.grade_level}'

student1 = Student('Alice', 15, '10th Grade')
print(student1)  # Name: Alice, Age: 15, Grade level: 10th Grade

student1.increment_age()
print(student1)  # Name: Alice, Age: 16, Grade level: 10th Grade

student1.update_grade_level('11th Grade')
print(student1)  # Name: Alice, Age: 16, Grade level: 11th Grade


# ==============================================================================
# Script 9: lst:solution_student_database
# Source line: 2046
# Caption: Implementing the  StudentDatabase class
# ==============================================================================
class Student:
    def __init__(self, student_id, name, age, grade_level):
        self.student_id = student_id
        self.name = name
        self.age = age
        self.grade_level = grade_level

    def __str__(self):
        return f'ID: {self.student_id}, Name: {self.name}, Age: {self.age}, Grade level: {self.grade_level}'

class StudentDatabase:
    def __init__(self):
        self.students = {}

    def add_student(self, student):
        if student.student_id not in self.students:
            self.students[student.student_id] = student
            print(f'Added {student.name} to the database.')
        else:
            print(f'Student with ID {student.student_id} already exists.')

    def remove_student(self, student_id):
        if student_id in self.students:
            print(f'Removed {self.students[student_id].name} from the database.')
            del self.students[student_id]
        else:
            print(f'Student with ID {student_id} not found.')

    def search_student(self, student_id):
        return self.students.get(student_id, 'Student not found.')

db = StudentDatabase()
alice = Student('001', 'Alice', 15, '10th Grade')
bob = Student('002', 'Bob', 16, '11th Grade')

db.add_student(alice)
db.add_student(bob)
print(db.search_student('001'))
db.remove_student('002')
print(db.search_student('002'))


# ==============================================================================
# Script 10: lst:solution_encapsulation_student
# Source line: 2105
# Caption: Encapsulation with private attributes, getters, and setters
# ==============================================================================
class Student:
    def __init__(self, name, age, grade_level):
        self.__name = name
        self.__age = age
        self.__grade_level = grade_level

    def get_name(self):
        return self.__name

    def set_name(self, name):
        if name:
            self.__name = name

    def get_age(self):
        return self.__age

    def set_age(self, age):
        if age >= 0:
            self.__age = age

    def get_grade_level(self):
        return self.__grade_level

    def set_grade_level(self, grade_level):
        if grade_level:
            self.__grade_level = grade_level

    def __str__(self):
        return f'Name: {self.__name}, Age: {self.__age}, Grade level: {self.__grade_level}'

student1 = Student('Alice', 15, '10th Grade')
print(student1.get_name())         # Alice
print(student1.get_age())          # 15
print(student1.get_grade_level())  # 10th Grade

student1.set_name('Bob')
student1.set_age(16)
student1.set_grade_level('11th Grade')
print(student1)  # Name: Bob, Age: 16, Grade level: 11th Grade


# ==============================================================================
# Script 11: lst:solution_university_student
# Source line: 2168
# Caption: Defining  Student and  UniversityStudent
# ==============================================================================
class Student:
    def __init__(self, name, age, grade_level):
        self.name = name
        self.age = age
        self.grade_level = grade_level

class UniversityStudent(Student):
    def __init__(self, name, age, grade_level, major):
        super().__init__(name, age, grade_level)
        self.major = major


# ==============================================================================
# Script 12: lst:solution_university_student_usage
# Source line: 2185
# Caption: Using the  UniversityStudent class
# ==============================================================================
student_instance = UniversityStudent('Alice', 20, 'Sophomore', 'Computer Science')
print(f'{student_instance.name} is a {student_instance.age}-year-old {student_instance.grade_level} majoring in {student_instance.major}.')


# ==============================================================================
# Script 13: lst:solution_method_overriding_university_student
# Source line: 2207
# Caption: Overriding a method in the  UniversityStudent class
# ==============================================================================
class Student:
    def __init__(self, name, age, grade_level):
        self.name = name
        self.age = age
        self.grade_level = grade_level

    def update_grade_level(self, new_grade_level):
        self.grade_level = new_grade_level

class UniversityStudent(Student):
    VALID_LEVELS = ['Freshman', 'Sophomore', 'Junior', 'Senior']

    def __init__(self, name, age, grade_level, major):
        super().__init__(name, age, grade_level)
        self.major = major

    def update_grade_level(self, new_grade_level):
        if new_grade_level in self.VALID_LEVELS:
            self.grade_level = new_grade_level
            print(f'Grade level updated to {new_grade_level}.')
        else:
            print(f"'{new_grade_level}' is not a valid university level.")


# ==============================================================================
# Script 14: lst:solution_method_overriding_university_student_usage
# Source line: 2236
# Caption: Using the overridden  update\_grade\_level() method
# ==============================================================================
alice = UniversityStudent('Alice', 20, 'Sophomore', 'Computer Science')
alice.update_grade_level('Masters')
alice.update_grade_level('Junior')


# ==============================================================================
# Script 15: lst:solution_polymorphism_vehicle_sound
# Source line: 2263
# Caption: Demonstrating polymorphism with the method  sound()
# ==============================================================================
class Vehicle:
    def sound(self):
        pass

class Car(Vehicle):
    def sound(self):
        return 'Vroom'

class Bicycle(Vehicle):
    def sound(self):
        return 'Ring ring'


# ==============================================================================
# Script 16: lst:solution_polymorphism_vehicle_sound_usage
# Source line: 2281
# Caption: Using polymorphism with  Car and  Bicycle
# ==============================================================================
vehicles = [Car(), Bicycle()]

for vehicle in vehicles:
    print(vehicle.sound())


# ==============================================================================
# Script 17: lst:solution_owner_animal
# Source line: 2310
# Caption: Using aggregation with the  Animal and  Owner classes
# ==============================================================================
class Animal:
    def __init__(self, name, species):
        self.name = name
        self.species = species

    def __str__(self):
        return f'{self.name} ({self.species})'

class Owner:
    def __init__(self, owner_name):
        self.owner_name = owner_name
        self.animals = []

    def add_animal(self, animal):
        self.animals.append(animal)
        print(f'{self.owner_name} now owns {animal}.')

    def show_animals(self):
        print(f"{self.owner_name}'s animals:")
        for animal in self.animals:
            print(animal)

alice = Owner('Alice')
whiskers = Animal('Whiskers', 'Cat')
buddy = Animal('Buddy', 'Dog')

alice.add_animal(whiskers)
alice.add_animal(buddy)
alice.show_animals()


# ==============================================================================
# Script 18: lst:solution_library_class
# Source line: 2360
# Caption: Implementing the  Library class
# ==============================================================================
class Book:
    def __init__(self, isbn, title, author, publication_year):
        self.isbn = isbn
        self.title = title
        self.author = author
        self.publication_year = publication_year

    def __str__(self):
        return f'ISBN: {self.isbn}, Title: {self.title}, Author: {self.author}, Year: {self.publication_year}'

class Library:
    def __init__(self):
        self.books = {}

    def add_book(self, book):
        if book.isbn not in self.books:
            self.books[book.isbn] = book
            print(f"Added '{book}' to the library.")
        else:
            print(f'Book with ISBN {book.isbn} already exists.')

    def remove_book(self, isbn):
        if isbn in self.books:
            print(f"Removed '{self.books[isbn]}' from the library.")
            del self.books[isbn]
        else:
            print(f'Book with ISBN {isbn} not found.')

    def search_book(self, isbn):
        return self.books.get(isbn, 'Book not found.')

library = Library()
hobbit = Book('978-0261102354', 'The Hobbit', 'J.R.R. Tolkien', 1937)
potter = Book('978-0747532743', "Harry Potter and the Philosopher's Stone", 'J.K. Rowling', 1997)

library.add_book(hobbit)
library.add_book(potter)
print(library.search_book('978-0261102354'))
library.remove_book('978-0747532743')
print(library.search_book('978-0747532743'))


# ==============================================================================
# Script 19: lst:solution_abstract_shape
# Source line: 2420
# Caption: Implementing the  Shape,  Rectangle, and  Triangle classes
# ==============================================================================
from abc import ABC, abstractmethod

class Shape(ABC):
    @abstractmethod
    def area(self):
        pass

    @abstractmethod
    def perimeter(self):
        pass

class Rectangle(Shape):
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

    def perimeter(self):
        return 2 * (self.width + self.height)

class Triangle(Shape):
    def __init__(self, base, height, side1, side2, side3):
        self.base = base
        self.height = height
        self.side1 = side1
        self.side2 = side2
        self.side3 = side3

    def area(self):
        return 0.5 * self.base * self.height

    def perimeter(self):
        return self.side1 + self.side2 + self.side3

rect = Rectangle(4, 6)
print(rect.area())       # 24
print(rect.perimeter())  # 20

tri = Triangle(3, 4, 3, 4, 5)
print(tri.area())        # 6.0
print(tri.perimeter())   # 12


# ==============================================================================
# Script 20: lst:solution_appliance_abstract_class
# Source line: 2493
# Caption: Implementing the  Appliance abstract class and its subclasses
# ==============================================================================
from abc import ABC, abstractmethod

class Appliance(ABC):
    @abstractmethod
    def turn_on(self):
        pass

    @abstractmethod
    def turn_off(self):
        pass

class WashingMachine(Appliance):
    def turn_on(self):
        print('Washing machine is now ON.')

    def turn_off(self):
        print('Washing machine is now OFF.')

class Oven(Appliance):
    def turn_on(self):
        print('Oven is now ON.')

    def turn_off(self):
        print('Oven is now OFF.')

washer = WashingMachine()
washer.turn_on()
washer.turn_off()

oven = Oven()
oven.turn_on()
oven.turn_off()


# ==============================================================================
# Script 21: lst:solution_online_store
# Source line: 2547
# Caption: Implementing an  OnlineStore with different product types
# ==============================================================================
class Item:
    def __init__(self, name, price):
        self.name = name
        self.price = price

    def __str__(self):
        return f'{self.name} (${self.price:.2f})'

class Book(Item):
    def __init__(self, name, price, author):
        super().__init__(name, price)
        self.author = author

    def __str__(self):
        return f'{self.name} by {self.author} (${self.price:.2f})'

class ElectronicDevice(Item):
    def __init__(self, name, price, brand):
        super().__init__(name, price)
        self.brand = brand

    def __str__(self):
        return f'{self.brand} {self.name} (${self.price:.2f})'

class OnlineStore:
    def __init__(self):
        self.products = []
        self.cart = []

    def add_product(self, item):
        self.products.append(item)

    def add_to_cart(self, item_name):
        for item in self.products:
            if item.name == item_name:
                self.cart.append(item)
                break

    def remove_from_cart(self, item_name):
        for item in self.cart:
            if item.name == item_name:
                self.cart.remove(item)
                break

    def finalize_order(self):
        total = sum(item.price for item in self.cart)
        print('Order summary:')
        for item in self.cart:
            print(item)
        print(f'Total: ${total:.2f}')

book = Book('The Great Gatsby', 10.99, 'F. Scott Fitzgerald')
phone = ElectronicDevice('iPhone', 999.99, 'Apple')

store = OnlineStore()
store.add_product(book)
store.add_product(phone)
store.add_to_cart('The Great Gatsby')
store.add_to_cart('iPhone')
store.finalize_order()


# ==============================================================================
# Script 22: lst:solution_playlist_music_album
# Source line: 2632
# Caption: Implementing the  MusicAlbum and  Playlist classes
# ==============================================================================
class MusicAlbum:
    def __init__(self, artist, title):
        self.__artist = artist
        self.__title = title
        self.__tracks = []

    def add_track(self, track):
        self.__tracks.append(track)

    def remove_track(self, track):
        if track in self.__tracks:
            self.__tracks.remove(track)

    def play_album(self):
        for track in self.__tracks:
            print(f'Playing: {track} by {self.__artist}')

class Playlist:
    def __init__(self, name):
        self.__name = name
        self.__albums = []

    def add_album(self, album):
        self.__albums.append(album)

    def remove_album(self, album):
        if album in self.__albums:
            self.__albums.remove(album)

    def play_playlist(self):
        for album in self.__albums:
            album.play_album()

album1 = MusicAlbum('Queen', 'A Night at the Opera')
album1.add_track('Bohemian Rhapsody')
album1.add_track("You're My Best Friend")

album2 = MusicAlbum('The Beatles', 'Abbey Road')
album2.add_track('Come Together')
album2.add_track('Something')

playlist = Playlist('My Favorite Albums')
playlist.add_album(album1)
playlist.add_album(album2)
playlist.play_playlist()


# ==============================================================================
# Script 23: lst:solution_game_rating
# Source line: 2703
# Caption: Implementing the  Game class with a rating system
# ==============================================================================
class Game:
    def __init__(self, name, developer):
        self.name = name
        self.developer = developer
        self.ratings = []

    def add_rating(self, rating):
        if 1 <= rating <= 5:
            self.ratings.append(rating)
        else:
            print('Invalid rating. Please enter a value between 1 and 5.')

    def average_rating(self):
        if not self.ratings:
            return 'No ratings yet.'
        avg = sum(self.ratings) / len(self.ratings)
        return f'Average rating: {avg:.2f} stars'

    def __str__(self):
        return f'{self.name} by {self.developer}. {self.average_rating()}'

game1 = Game('Minecraft', 'Mojang')
game1.add_rating(4)
game1.add_rating(5)
game1.add_rating(5)
game1.add_rating(3)

print(game1)  # Minecraft by Mojang. Average rating: 4.25 stars


# ==============================================================================
# Script 24: lst:solution_bank_savings_account
# Source line: 2758
# Caption: Implementing the  BankAccount and  SavingsAccount classes
# ==============================================================================
class BankAccount:
    def __init__(self, account_number, initial_balance=0):
        self.account_number = account_number
        self.balance = initial_balance

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            print(f'Deposited ${amount}. New balance: ${self.balance}')
        else:
            print('Invalid deposit amount.')

    def withdraw(self, amount):
        if amount > 0 and amount <= self.balance:
            self.balance -= amount
            print(f'Withdrew ${amount}. New balance: ${self.balance}')
        elif amount > self.balance:
            print('Insufficient funds.')
        else:
            print('Invalid withdrawal amount.')

    def check_balance(self):
        return self.balance

class SavingsAccount(BankAccount):
    def __init__(self, account_number, initial_balance=0, interest_rate=0.01):
        super().__init__(account_number, initial_balance)
        self.interest_rate = interest_rate

    def apply_interest(self):
        interest = self.balance * self.interest_rate
        self.balance += interest
        print(f'Applied interest of ${interest:.2f}. New balance: ${self.balance:.2f}')

account = BankAccount('12345', 100)
print(f'Current balance: ${account.check_balance()}')
account.deposit(50)
account.withdraw(20)
print(f'Current balance: ${account.check_balance()}')

savings = SavingsAccount('67890', 1000, 0.02)
savings.apply_interest()
print(f'Current balance: ${savings.check_balance()}')


# ==============================================================================
# Script 25: lst:solution_newstr
# Source line: 2833
# Caption: Defining the class  NewStr
# ==============================================================================
class NewStr(str):
    def pop(self):
        return NewStr(self[:-1])

    def append(self, x):
        return NewStr(self + x)

    def reverse(self):
        return NewStr(self[::-1])

s = NewStr('hello')
print(s.pop())       # hell
print(s.append('!')) # hello!
print(s.reverse())   # olleh


# ==============================================================================
# Script 26: lst:solution_newtuple
# Source line: 2873
# Caption: Defining the class  NewTuple
# ==============================================================================
class NewTuple(tuple):
    def pop(self):
        return NewTuple(self[:-1])

    def append(self, x):
        return NewTuple(self + (x,))

    def sort(self):
        return NewTuple(tuple(sorted(self)))

    def reverse(self):
        return NewTuple(self[::-1])

t = NewTuple((4, 1, 7, 2))

print(t.pop())      # (4, 1, 7)
print(t.append(5))  # (4, 1, 7, 2, 5)
print(t.sort())     # (1, 2, 4, 7)
print(t.reverse())  # (2, 7, 1, 4)

print(t)            # (4, 1, 7, 2)


# ==============================================================================
# Script 27: lst:solution_publishing_house
# Source line: 2929
# Caption: Implementing the  Book and  IllustratedBook classes
# ==============================================================================
class Book:
    total_books = 0

    def __init__(self, title, author, price, page_count):
        self.title = title
        self.author = author
        self.price = price
        self.page_count = page_count
        Book.total_books += 1

    def show_details(self):
        return (
            f'Title: {self.title}, Author: {self.author}, '
            f'Price: ${self.price:.2f}, Pages: {self.page_count}'
        )

    def update_price(self, new_price):
        self.price = new_price

    @classmethod
    def show_total_books(cls):
        return cls.total_books

class IllustratedBook(Book):
    def __init__(self, title, author, price, page_count, illustrator):
        super().__init__(title, author, price, page_count)
        self.illustrator = illustrator

    def show_details(self):
        return (
            f'{super().show_details()}, Illustrator: {self.illustrator}'
        )

    def show_illustrator(self):
        return f'Illustrator: {self.illustrator}'

book1 = Book('The Little Prince', 'Antoine de Saint-Exupéry', 9.90, 96)
book2 = IllustratedBook('Illustrated Tales', 'Charles Perrault', 12.50, 128, 'Jean Dupuis')

print(book1.show_details())
print(book2.show_details())
print(book2.show_illustrator())
print(Book.show_total_books())  # 2
