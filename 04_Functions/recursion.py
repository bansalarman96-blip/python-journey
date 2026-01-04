# Recursion example
# Function jo khud ko call kare = recursion

def count_down(n):
    if n == 0:          # base condition
        return
    print(n)
    count_down(n - 1)

count_down(5)



# Recursion ke 2 rules:
# 1. Base condition (warna infinite loop)
# 2. Function khud ko call kare


# Factorial using recursion

def factorial(n):
    if n == 0 or n == 1:
        return 1
    return n * factorial(n - 1)

print(factorial(5))  # 120


#Fibonacci using recursion

def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)

print(fibonacci(6))  # 8
