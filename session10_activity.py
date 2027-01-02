# CSA0822 | Python Programming | Slot D | Session 10
# Conditional, number-based and string programs
# Run the whole file with Python 3 or run each numbered section separately.

# 1. Check whether a number is even or odd.
number = int(input("Integer = "))
if number % 2 == 0:
    print("Even")
else:
    print("Odd")

# 2. Check whether a number or word reads the same in both directions.
text = input("Number or word = ").strip().lower()
if text and text == text[::-1]:
    print("Palindrome")
else:
    print("Not a palindrome")

# 3. Reverse the digits of an integer, keeping its sign.
number = int(input("Number to reverse = "))
remaining = abs(number)
reverse = 0
while remaining > 0:
    digit = remaining % 10
    reverse = reverse * 10 + digit
    remaining //= 10
if number < 0:
    reverse = -reverse
print("Reversed number =", reverse)

# 4. Count vowels in a string, including uppercase letters.
word = input("Text for vowel count = ")
count = 0
for letter in word.lower():
    if letter in "aeiou":
        count += 1
print("Vowels =", count)

# 5. Find the largest of three integers using conditions.
a, b, c = map(int, input("Three integers = ").split())
if a >= b and a >= c:
    largest = a
elif b >= a and b >= c:
    largest = b
else:
    largest = c
print("Largest =", largest)

# Sample input and output, set A
# Integer = 15
# Odd
# Number or word = 121
# Palindrome
# Number to reverse = 12345
# Reversed number = 54321
# Text for vowel count = Programming
# Vowels = 3
# Three integers = 25 48 32
# Largest = 48

# Sample input and output, set B
# Integer = -8
# Even
# Number or word = 123
# Not a palindrome
# Number to reverse = -1200
# Reversed number = -21
# Text for vowel count = Education
# Vowels = 5
# Three integers = 9 9 2
# Largest = 9
