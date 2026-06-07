def is_odd_palindrome(num):
    # 1. Check if the number is mathematically odd
    if num % 2 == 0:
        return False
        
    # 2. Check if it reads the same forwards and backwards
    num_str = str(num)
    return num_str == num_str[::-1]

def generate_odd_palindromes(limit):
    # Step by 2 to only check odd numbers, saving processing time
    odd_palindromes = []
    for i in range(1, limit + 1, 2):
        if is_odd_palindrome(i):
            odd_palindromes.append(i)
    return odd_palindromes

# --- Test It Out ---
print(f"Is 131 an odd palindrome? {is_odd_palindrome(131)}")
print(f"Is 242 an odd palindrome? {is_odd_palindrome(242)}")

print(f"\nOdd palindromes up to 200:")
print(generate_odd_palindromes(200))