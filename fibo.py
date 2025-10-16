def fib_recursive(n): 
    if n <= 1:
        return n 
    else:
        return fib_recursive(n - 1) + fib_recursive(n - 2) # Main Code
    
    
n = int(input("Enter the number of terms: "))
print("Fibonacci Series using recursion:")
for i in range(n):
    print(fib_recursive(i), end=" ")

def fib_non_recursive(n):
    a, b = 0, 1
    print("Fibonacci Series using iteration:")
    if n <= 0:
        print("Invalid input") 
    elif n == 1:
        print(a) 
    else:
        print(a, b, end=" ")
    
    for i in range(2, n):
        c  = a + b
        print(c, end=" ")
        a, b = b, c

n = int(input("\nEnter the number of terms: "))
fib_non_recursive(n)
