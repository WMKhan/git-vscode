def is_palindrome(number):
    original = number
    reversed_number = 0

    while number > 0:
        digit = number % 10
        reversed_number = reversed_number * 10 + digit
        number //= 10

    return original == reversed_number

# Example usage
num = 121
if is_palindrome(num):
    print(f"{num} is a palindrome number")
else:
    print(f"{num} is not a palindrome number")

