# # assignment operators
# num = 20
# num **= 10
# print("num :", num) 

# # logical operators
# a = 20
# b = 10
# print( not (a < b))
# print(not (a > b))

# a = 20
# b = 10
# val1 = True
# val2 = True
# print("AND operator:", val1 and val2)
# print("OR operator:", (a == b) or (a > b)

# # type conversion
# a = int("10")
# b = 20.34
# print(type(a))

# side = int(input("side of square:"))
# print("area of square:", side * side)

# A = int(input("first number:"))
# B = int(input("second number:"))

# print("avg:", int(A + B) / 2)

# A = int(input("first number:"))
# B = int(input("second number:"))

# print(A >= B)

# a = int(input("enter the first number :"))
# b = int(input("enter the second number :"))

# print("sum of a and b is :", a + b)

# num1 = int(input("enter the first number :"))
# num2 = int(input("enter the second number :"))
# operation = input("enter the operation(+, -, *, /):")

# if operation == "+":
#     print("addition of two numbers is :", num1 + num2)

# elif operation == "-":
#     print("substraction of two numbers is :", num1 - num2)

# elif operation == "*":
#     print("multiplication of two numbers is :", num1 * num2)

# elif operation == "/":
#     print("division of two numbers is :", num1 / num2)

# else:
#     print("program ended..")

# numbers = [12, 7, 18, 5, 24, 9]

# greater = []
# num = 0

# for num in numbers:
#     if num >= 10:
#         print("greater :", num)
#         greater.append(num)

# count = 0

# for num in numbers:
#     if num  % 2 == 0:
#         print(num)
#         count += 1
# print(count)


# dev = []
# count = 0
# for i in range(1, 101):   # how many numbers are divisible by 5 in the range of 1 to 100 and display those numbers.
#     if i % 5 == 0:
#         dev.append(i)
#         count += 1

# print(count)
# print(dev)

# Marks = 82

# if Marks >= 80:
#     print("Passed...")   # nesting in which we can pass if condition within if condition.
#     if Marks <=30:
#         print("fail...")

# else:
#     print("program ended...")

# marks1 = int(input("enter the marks1 :"))
# marks2 = int(input("enter the marks2 :"))
# marks3 = int(input("enter the marks3 :"))

# calculate = (100*(marks1 + marks2 + marks3))/300

# if calculate >= 40:
#     print("you passed..")

# elif calculate >= 33:
#     print("you are passed...")

# else:
#     print("you failed....")

# name = input("enter your name :")

# if (len(name) < 10):
#     print("less character")

# else:
#     print("welocome", name)
#EX:
# message1 = "make a lot of money"
# message2 = "Buy now"
# message3 = "Click the link"
# message4 = "Subscribe this"

# message = input("enter the message :")

# if message1.lower() and message1.capitalize() in message.lower():  # to check whether the message is spam or not in captial as well as small letter.
#     print("spam message")
# elif message2.lower() and message2.capitalize() in message.lower():
#     print("spam message")
# elif message3.lower() and message3.capitalize() in message.lower():
#     print("spam message")
# elif message4.lower() and message4.capitalize() in message.lower():
#     print("spam message")
# else:
#     print("not a spam message")

# marks = int(input("enter the marks :"))

# if(marks <= 100 and marks >= 90):
#     print("EX")
# elif(marks <= 90 and marks >= 80):  # no need to use print function in elif cond. because it execeute only when cond. is true.
#     print("A")
# elif(marks <= 80 and marks >= 70):
#     print("B")
# elif(marks <= 70 and marks >= 60):
#     print("C")
# elif(marks <= 60 and marks >= 50):
#     print("D")
# else:
#     print("F")

#EX1: expression execution:
# A,B = 2,3
# TXT = "@"
# print(A*TXT*B) # string and numeric value can operate together with * symbol(repeatition).

# #Ex2:
# A,B = "2", 3
# TXT = "@"
# print((A+TXT)*B)  # string and string can operate with '+' symbol(concatenation).

# EX: if/else ternary operator <var>=(val1)if<condition>else(val2)

# fruit = ("enter food :")
# consume = "yes" if fruit == "mango" else "no"  # we can write it in the form of variable as well as print function.
# print(consume)

# age = input("enter your age :")  # you can write it in the form of statement.
# print("you can drive vehicle") if age >= "18" or age <= "70" else print("you cannot drive vehicle")

# Ex: clever if/else ternary operator <var>(false_val,true_val)[<condition>]

# age = int(input("enter your age :"))
# vote = ("yes", "no") [age <= 18]
# print(vote)

