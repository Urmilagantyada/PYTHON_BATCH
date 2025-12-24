
# Create a class Person whose constructor takes age as an argument. Raise a
# ValueError if the age is less than 0.

# class person:
#     def __init__(self, age):
#         if age<0:
#             raise ValueError("Age cannot be less than 0")
#         self.age = age
# p1=person(20)
# p2=person(-1)

# • Write a function named find_length(obj) that uses a loop to calculate the
# length of the given object without using the built-in len() function. The
# function should return the calculated length if the object is iterable. If a
# non-iterable object such as an integer is passed, the function should raise and
# handle a TypeError, and print an appropriate error message explaining what
# happens when an integer is sent as input.

# def find_length(obj):
#     try:
#         count=0
#         for i in obj:
#             count+=1
#         return count
#     except TypeError:
#         print("Type Error")
# print(find_length("Python"))
# print(find_length(100))

# • Create a class Student with an attribute marks. Implement a method
# set_marks(marks) that raises a ValueError if marks are not in the range 0 to
# 100.

# class Student:
#     def __init__(self):
#         self.marks=0
#     def set_marks(self,marks):
#         try:
#             if marks<0 or marks>100:
#                 raise ValueError("marks must be between 0 and 100")
#             self.marks=marks
#             print("Marks set successfully")
#         except ValueError as e:
#             print("error",e)
# s1=Student()
# s1.set_marks(100)
# s1.set_marks(150)

# • Create a custom exception named InvalidAgeError. Create a class Voter with a
# method check_eligibility(age) that raises this exception if age is less than 18.

# class Vote:
#     de

# n = int(input())
#
# if n == 0:
#     print("Oh! I got Zero(0)")
# else:
#     if n < 0:
#         n = abs(n)
#
#     for i in range(1, n + 1):
#         c = i
#         for j in range(1, n - i + 1):
#             print(" ", end="")
#         for l in range(1, i):
#             print(c, end="")
#             c = c - 1
#
#         for k in range(1, i + 1):
#             print(k, end="")
#
#         print()
#
#          1
#         212
#        32123
#       4321234

# def is_prime(n):
#     if n<=1:
#         return False
#     for i in range(2,map(int,input().split(n)+1)):
#         if n%i==0:
#             return False
#     return True
# n=int(input())
# e=int(input())
# if n<=0 or e<=0:
#     print("Invalid Input")
# else:
#     sum=0
#     c=0
#     def is_prime(n,e+1):
#         c=c+1
#         sum=sum+c
#         print(sum)

# l = list(map(int, input().split()))
#
# for num in l:
#     if num > 1:
#         is_prime = True
#         for i in range(2, num):
#             if num % i == 0:
#                 is_prime = False
#                 break
#         if is_prime:
#             print(num, end=" ")

# n=int(input())
# if n<=0:
#     print("Invalid Input")
# else:
#     for i in range(1,n+1):
#         for j in range(1,n-i+2):
#             if i==1 or j==1 or j==n-i+1:
#                 print("*",end=" ")
#             else:
#                 print(" ",end=" ")
#         print()



