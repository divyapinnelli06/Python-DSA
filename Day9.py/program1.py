#product of all numbers using recursion
def product(n):
    if n<=1:
        return 1
    return n * product(n - 1)
n = int(input("Enter a number: "))
print("Product =", product(n))      


def factorial(n):
    if n==1:
        return 1
    return n * factorial(n - 1)
n = int(input("Enter a number: "))
print("factorial=", factorial(n))      
