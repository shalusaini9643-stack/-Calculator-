print("Here is a simple Calculater")
print("enter the first number")
a=int(input())
print("enter the second number")
b=int(input())
print("enter the operation you want to perform:+,-,*,/,//,%,***")
operation=input()
if operation=='+':
	print("the sum is",a+b)
if operation=='-':
	print("the difference is",a-b)
if operation=='*':
	print("the product is",a*b)
if operation=='/':
	print("the quotient is",a/b)
if operation=='//':
	print("the floor division is",a//b)
if operation=='%':
	print("the modulus is",a%b)
if operation=='**':
	print("the exponentiation is",a**b)
