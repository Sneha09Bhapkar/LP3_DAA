'''# Recursive function
def fib_recursive(n):
    if n <= 1:
        return n
    return fib_recursive(n-1) + fib_recursive(n-2)

# Corrected Non-Recursive (Iterative) function
def fib_iterative(n):
    if n <= 1:
        return n

    a, b = 0, 1
    for _ in range(2, n + 1):
        a, b = b, a + b
    return a

# Main Program
n = int(input("Enter how many Fibonacci numbers: "))

print("\nFibonacci Series (Recursive):")
for i in range(n):
    print(fib_recursive(i), end=" ")

print("\n\nFibonacci Series (Non-Recursive):")
for i in range(n):
    print(fib_iterative(i), end=" ")'''
    
def recursive_fibonacci(n): 
    if n <= 1:
        return n
    return recursive_fibonacci(n-1) + recursive_fibonacci(n-2)


def non_recursive_fibonacci(n):
    first = 0
    second = 1
    print(first)
    print(second)
    
    for i in range(2, n):
        third = first + second
        print(third)
        first, second = second, third


if __name__ == "__main__":
    n = 5
    
    print("Recursive Fibonacci:")
    for i in range(n): 
        print(recursive_fibonacci(i))
    
    print("Non-recursive Fibonacci:")
    non_recursive_fibonacci(n)
