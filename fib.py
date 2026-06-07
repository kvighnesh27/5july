def fibonacci(n):
    # 1. Base Cases: The stopping conditions
    if n <= 0:
        return 0
    elif n == 1:
        return 1
    
    # 2. Recursive Step: The function calls itself
    else:
        return fibonacci(n - 1) + fibonacci(n - 2)

# --- Generate the Series ---
print("Fibonacci series from index 0 to 10:")

# We loop from 0 to 10, calling our recursive function for each position
for i in range(11): 
    print(fibonacci(i), end=" ")