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

Marks = 82

if Marks >= 80:
    print("Passed...")
    if Marks <=30:
        print("fail...")

else:
    print("program ended...")
    


