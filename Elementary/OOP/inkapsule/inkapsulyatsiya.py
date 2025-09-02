"""                    Public -> publichnyi
Inkaptsulyatsiya ->    Protected -> zashishennyi
                       Private -> zakrytyi
"""

# class Adam:
#     def __init__(self, surname, password):
#         self.__surname = surname
#         self.__password = password
#
#     def chek__password(self):
#         return self.__surname
#     def chek_password(self):
#         return self.__password
#
# a = Adam('Asanov', 99999)
# print(a, a.chek_password())
# #protected
# class User:
#     def __init__(self, name, salary):
#         self.name = name
#         self._salary = salary
#
#     def info(self):
#         print(f'Menin atym {self.name}, men{self._salary} ')
# u = User('Uson', 50000)
# u.info()
#
# class BankAccount:
#     def __init__(self, owner):
#         self.owner = owner
#         self._balance = 0
#
#     def deposit(self, amount):
#         self._balance = amount
#
#     def get_balance(self):
#         return f'Balanc {self._balance} somgo toluktaldy'
#
# acc = BankAccount('Asan')
# acc.deposit(500)
# acc.deposit(1500)
# print(acc.get_balance())

# class Animal:
#     def __init__(self):
#         self._type = "Mamont"  # protected атрибут
#
# class Dog(Animal):
#     def print_type(self):
#         print(self._type)  # Мураскер класс _type'ка жеткиликтүү
#
# dog = Dog()
# dog.print_type()   # Mamont
# print(dog._type)   # Иштейт, бирок колдонуу сунушталбайт (protected)
#
# from turtle import *
# from colorsys import *
# bgcolor('black')
# speed(0)
# h = 0
# for i in range(200):
#     h +=0.0015
#     color(hsv_to_rgb(h, 1, 1))
#     goto(0,0)
#     fd(i)hhjkjkk
#     50(circle, 100)
#     rt(10)