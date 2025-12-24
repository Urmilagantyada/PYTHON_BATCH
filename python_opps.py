# 1)Q1. Create a class Animal with make_sound() and derived classes Dog, Cat, Cow that
# override it.
# Demonstrate polymorphism by iterating over a list of different animal objects and calling
# make_sound().

# class Animal:
#     def make_sound(self):
#         print("Making sound")
# class Dog(Animal):
#     def make_sound(self):
#         print("Bark")
# class Cat(Animal):
#     def make_sound(self):
#         print("moew")
# class Cow(Animal):
#     def make_sound(self):
#         print("moo")
# cat1=Cat()
# dog1=Dog()
# cow1=Cow()
# cat1.make_sound()
# dog1.make_sound()
# cow1.make_sound()
#
#
#
# Q2. Write a function operate(device) that calls device.start().
# Pass in objects of Car, Computer, and WashingMachine — all of which define a start()
# method, but share no inheritance relationship.
# Show that Python’s polymorphism works through behavior, not type.

# class car:
#      def start(self):
#          print("car starting")
# class Computer:
#     def start(self):
#         print("computer starting")
# class washing_mehine:
#     def start(self):
#         print("washing mehine starting")
#
# def operate(device):
#     device.start()
# operate(Computer())
# operate(washing_mehine())
# operate(car())
#


# class vector:
#     def __init__(self,x,y):
#         self.x=x
#         self.y=y
#     def __add__(self,other):
#         return vector(self.x+other.x,self.y+other.y)
#     def __eq__(self,other):
#         return self.x==other.x and self.y==other.y
#     def __repr__(self):
#         return f"({self.x},{self.y})"
# v1=vector(2,3)
# v2=vector(4,1)
# print(v1+v2)
# print(v1==vector(2,3))
# print(v1==v2)

#
# class Transport:
#     def move(self):
#         print("I am moving")
# class Bus(Transport):
#     def move(self):
#         super().move()
#         print("bus moving")
# class Bike(Transport):
#     def move(self):
#         super().move()
#         print("bike moving")
# bus1=Bus()
# bike=Bike()
# bus1.move()
# bike.move()

# from abc import ABC,abstractmethod
# class Notification(ABC):
#     @abstractmethod
#     def send(self):
#         pass
# class  emailnotifaction(Notification):
#     def send(self):
#         print("Email Notification")
# class smsnotifaction(Notification):
#     def send(self):
#         print("Sms Notification")
# email=emailnotifaction()
# sms=smsnotifaction()
#
# email.send()
# sms.send()

# class Payment:
#     def process(self, amount):
#         print("Payment process")
#
# class CreditCardPayment(Payment):
#     def process(self,amount,card_type):
#         print(f"processing {card_type}")
# p=Payment()
# p.process(500)
# cc=CreditCardPayment()
# cc.process(500,"visa")
#
# class Sorter:
#     def change(self,strategy):
#         self.strategy = strategy
#       def sort(self):
#           self.strategy.logic()
#
# class BS:
#     def logic(strategy):
#         print("BS is started")
# class MS:
#     def logic(strategy):
#         print("MS is started")
# class QS:
#     def logic(strategy):
#         print("QS is started")
# s=Sorter()
# s.change(BS())
# s.change(MS())
# s.change(QS())




# class Account:
#     def withdraw(self, amount):
#         print(f'Withdrawing {amount} from your account')
# class SavingsAccount(Account):
#     def withdraw(self, amount):
#         print(f'Withdrawing {amount} from savings account')
# class PremiumSavingsAccount(SavingsAccount):
#     def withdraw(self,amount):
#         super().withdraw(amount)
#         print(f"Extra benefits applied for Premium Savings Account")
# a=Account()
# s=SavingsAccount()
# p=PremiumSavingsAccount()
# a.withdraw(100)
# s.withdraw(100)
# p.withdraw(100)

# class Circle:
#     def draw(self):
#         print("Circle draw")
# class Rectangle:
#     def draw(self):
#         print("Rectangle draw")
# class Square:
#     def draw(self):
#         print("Square draw")
# class Car:
#     def draw(self):
#         print("Car draw")
# def draw(shape):
#     shape.draw()
# c=Circle()
# r=Rectangle()
# s=Square()
# car=Car()
# draw(c)
# draw(r)
# draw(s)
# draw(car)
#
# class UPI:
#     def pay(self):
#         print("UPI pay")
# class card:
#     def pay(self):
#         print("card")
# def cash:
#     def pay(self):
#         print("cash")
# def handle(payment):
#     payment.pay()





