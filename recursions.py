#printing numbers from 1 to n (1-5)
def count(n):
    if n == 0:
        return
    count(n-1)
    print(n)

num = int(input("Enter a number: "))
count(num)

def count(n):
    if n == 0:
        return
    print(n)
    count(n-1)
    

num = int(input("Enter a number: "))
count(num)

#finding sum of numbers
def sum_numbers(n):
    if n == 0:
        return 0
    return n+sum_numbers(n-1)

num = int(input("Enter a number: "))
result = sum_numbers(num)

print("Sum =", result)

#calculating factorial
def factorial(n):
    if n == 0 or n==1:
        return 1
    return n*factorial(n-1)

num = int(input("Enter a number: "))
result = factorial(num)

print("Factorial =", result)

#fibonacci position
def fibonacci(n):
    if n==0:
        return 0
    if n==1:
        return 1
    return fibonacci(n-1) + fibonacci(n-2)

num = int(input("Enter a number: "))
result = fibonacci(num)

print(result)