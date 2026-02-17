def factorial(x):
    """This is a recursive function to calculate the factorial"""
    if x==0 or x==1:
        return 1
    else:
        return x*factorial(x-1)
print(factorial.__doc__)
print("Factorial of 0 is",factorial(0))
print("Factorial of 1 is",factorial(1))
print("Factorial of 32 is",factorial(32))