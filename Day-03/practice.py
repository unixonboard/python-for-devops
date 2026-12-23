import sys
import os

# def add(a,b):
#     add = a + b
#     return add

# def sub(a,b):
#     sub = a - b
#     return sub

# def mul(a,b):
#     mul = a * b
#     return mul

# def div(a,b):
#     div = a / b
#     return div

# a = int(input("Enter first number: "))
# b = int(input("Enter second number: "))
# operations = input("Enter operation (add, sub, mul, div): ")    

# if operations == "add":
#     output = add(a,b)
# elif operations == "sub":
#     output = sub(a,b)
# elif operations == "mul":
#     output = mul(a,b)
# elif operations == "div":
#     output = div(a,b)

# print(output)
print(os.getenv("APITOKEN"))