# def fibonacci(n):
#     if (n == 0):
#         return 0
#     elif(n==1):
#         return 1
#     else:
#         fibonacci(n) == fibonacci(n-1)+fibonacci(n-2)
# n=10
# for i in range(n):
#     print(f"First {n} Fibonacci numbers: {fibonacci}")
        

  

def fibonacci_recursive(n):
    if n <= 0:
        return 0
    elif n == 1:
        return 1
    else:
        return fibonacci_recursive(n - 1) + fibonacci_recursive(n - 2)

# Example usage
n = 10
fib_numbers = [fibonacci_recursive(i) for i in range(n)]
print(f"First {n} Fibonacci numbers: {fib_numbers}")
