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
# print(greater)

# numbers = [12, 45, 56, 67, 35, 67, 34]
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
#     print("Passed...")   # nesting if in which we can pass if condition within if condition.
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

#EX: practice with loop, nested loop, while loop.

# for i in range(5):
#     print("hello")

# while True :
#     print("hello world")

# count = 1
# while count <= 5:
#     print(count)
#     count +=1

# print("loop ended")

# i = 1
# while i <= 5 :
#     print("hello")
#     i += 1

# print("loop ended")

# list = []
# for i in range(1, 101):
#     if i % 3 == 0:           # we can perform this too but loop make the program much easier.
#         list.append(i)
        
# print(list)

# count = 1
# while count <= 100 :   #wap to print no. from 1 to 100.
#     print(count)
#     count += 1

# num = int(input("enter the no :"))
# i = 1
# while i <= 10 :
#     print(num * i) # wap to print multplication of 3.
#     i += 1

# i = 100
# while i >= 1 :  # wap to print no. from 100 to 1.
#     print(i)
#     i -= 1

# nums = [1, 3, 5, 9, 29, 68, 92, 100]

# i = 0
# while i < len(nums):
#     print(nums[i])
#     i += 1 


# idx = 0
# while idx < len(nums):  # wap to to print the element from the list while using the loop. 
#     print(nums[idx])
#     idx += 1

# nums = int(input("enter the number :"))

# i = 1
# while i <= 10:  # wap to print the multiplication of the no. given the user.
#     print(nums*i)
#     i += 1

# info = [1, 34, 56, 78, 91, 100]

# i = 0
# while i < len(info): # wap to print the element from the list using loop.
#     print(info[i])
#     i += 1

# nums = (1, 23, 45, 56, 78, 98, 100)
# x = 56

# i = 0 
# while i < len(nums) :
#     if(nums[i] == x):
#         print("element found at idx :", i)# wap to find the element from the tupple using loop.
#     else :
#         print("finding...")

#     i += 1

# i = 0
# while i <= 5 :
#     print(i)
#     if (i == 3): # using a break statement in the loop.
#         break
#     i += 1

# print("end of loop")

# i = 0
# while i <= 19 :
#     print(i)

#     if (i == 15) :
#         break
#     i += 1

# print("end the loop")

# i = 0
# while i <= 10:
#     if(i % 3 == 0):
#         i += 1
#         continue  # continue statment used to skip the current iteration and move to the next iteration in loop.
#     print(i)
#     i += 1

# i = 0
# while i <= 10:
#     if (i % 2 == 0):
#          i += 1
#          continue  #continue statment is used to skip the current iteration and move to the next iteration in the loop.
#     print(i)
#     i += 1

# print("end of loop")


# count = 0
# while count <= 5: # while loop condition is used to print no. from 0 to 5 , according to the condition. 
#     print(count)
#     count += 1

# i = 1
# while i <= 1000:
#     print("hello", i) #
#     i += 1

# i = 1
# while i <= 10: # print no. from 1 to 10. 
#     print(i)
#     i += 1

# print("loop ended")

# count = [1, 2, 45, 15, 46, 77, 89, 91, 100]

# idx = 0
# while idx < len(count):
#     print(count[idx])
#     idx += 1

# nums = (1, 23, 45, 56, 67, 87, 99, 100)

# x = 87

# i = 0
# while i < len(nums) :
#     if(nums[i] == x) :
#         print("element found at i :", i)

#     else :
#         print("finding...")
#     i += 1

# i = 1
# while i <= 10:
#     print(i)
#     i += 1

# nums = [1, 3, 13, 45, 65, 77, 89, 98, 100]

# idx = 0
# while idx < len(nums) : # wap to print element from list using loop.
#     print (nums[idx])
#     idx += 1

# i = 0
# while i <= 10 :
#     print(i)
#     if(i == 5) :
#         break
#     i += 1
# print("end of loop")

# i = 0
# while i <= 10 :
#     if(i == 5) :
#         i += 1
#         continue # skip statment is used to skip the current iteration and move to the next iteration.

#     print(i)
#     i += 1

# veggies = ["onion", "tomato", "garlic", "capsicum"]

# for item in veggies : # for loop is used for sequencial traversal.
#     print(item) # we can print the value of any data type without going in while loop.

# nums = [1, 3, 6, 8, 0]

# for el in nums: # print element using for loop.
#     print(el)

# list = [12, 37, 46, 89, 98]

# for item in list :
#     print(item)    # print element using for loop with else statement.

# else:
#     print("end")


# list = [1, 34, 45, 67, 78, 90]

# for el in list :
#     print(el)

# num = int(input("enter the number :"))

# for i in range(1, 11):   # wap to print multiplication of n number with range function.
#     print(num * i)


# tuple = (1, 12, 23, 24, 56, 67, 78, 68, 89, 99)
# x = 68

# idx = 0
# for el in tuple :
#     if (el == x) :
#         print("element found at idx :", idx)
#         break

#     idx += 1
#EX:
# num = int(input("enter the number :"))

# sum = 0
# for i in range(1, num+ 1):    # wap to find the sum of n natural no. with for loop
#     sum += i

# print(sum)

# n= 7
# sum = 0
# i = 1

# while i <= n:    # same program performed by using while loop.
#     sum += i      # (sum = sum+1)
#     i += 1

# print(sum)  
#EX:
# n = int(input("enter the number :"))
# fact = 1
# for i in range(1, n + 1):   # wap to find factorial of n number by for loop.
#     fact *= i

# print(fact)

# n = int(input("enter the number :"))
# fact = 1
# i = 1

# while i <= n:             # wap to find factorial of n no. with while loop.
#     fact *= i
#     i += 1
    
# print(fact)

# num = [12, 34, 56, 68, 32, 25, 68, 35]

# count = 0
# while count < (len(num)):   # to find the index
#     print(count)
#     count+=1

# num = [12, 34, 64, 56, 34, 88, 45, 78]

# i = 0
# for i in num:         # for loop
#     print(i) 
# i = 0
# while i < len(num):    # using while loop
#     print(num[i])
#     i += 1

# n = int(input("enter the no :"))

# for i in range(1, 11):
#     print(n * i)

# l = ["Rahul", "Sachin", "Suraj", "Sanjeev"]

# for i in l:
#     if(i.startswith("S")):
#         print("hello", i)

# n = int(input("enter the no:"))
# fact = 1
# for i in (1, n + 1):
#     fact  = fact * i

# print(fact)

# for i in range(4):
#     for j in range(4 - i - 1):
#         print(" ", end=" ")

#     for k in range(i + 1):
#         print("*", end=" ")

#     print()    

# for  i in range(5):
#     for j in range(i + 1):
#         print("*", end=" ")
#     print()

# n = int(input("enter the no:"))

# for i in range(1, n+1):
#     for j in range(n-i-1):
#         print(" ", end=" ")

#     for k in range(i + 1):
#         print("*", end=" ")

#     print()

# name = "lowleveloptimizedbackendcprogramming"

# for i in name:                       # for loop iterates over string.
#     print(i)
#     if(i == "c"):
#         print("repeated", i)

colors = ["red", "green", "blue", "yellow", "black"]

for color in colors:
    print(color)
    for i in color:
        print(i)