"""
Python Basics - Fundamental Concepts
This file demonstrates core Python concepts for beginners
"""

# 1. VARIABLES AND DATA TYPES
print("="*50)
print("1. VARIABLES AND DATA TYPES")
print("="*50)

# String
name = "Python"
print(f"String: {name}")

# Integer
age = 30
print(f"Integer: {age}")

# Float
price = 19.99
print(f"Float: {price}")

# Boolean
is_active = True
print(f"Boolean: {is_active}")

# List
colors = ["red", "green", "blue"]
print(f"List: {colors}")

# Tuple (immutable)
coordinates = (10, 20)
print(f"Tuple: {coordinates}")

# Dictionary
person = {"name": "Alice", "age": 25}
print(f"Dictionary: {person}")


# 2. ARITHMETIC OPERATIONS
print("\n" + "="*50)
print("2. ARITHMETIC OPERATIONS")
print("="*50)

a = 10
b = 3

print(f"Addition: {a} + {b} = {a + b}")
print(f"Subtraction: {a} - {b} = {a - b}")
print(f"Multiplication: {a} * {b} = {a * b}")
print(f"Division: {a} / {b} = {a / b}")
print(f"Floor Division: {a} // {b} = {a // b}")
print(f"Modulus: {a} % {b} = {a % b}")
print(f"Exponentiation: {a} ** {b} = {a ** b}")


# 3. STRING OPERATIONS
print("\n" + "="*50)
print("3. STRING OPERATIONS")
print("="*50)

text = "Hello, World!"
print(f"Original: {text}")
print(f"Length: {len(text)}")
print(f"Uppercase: {text.upper()}")
print(f"Lowercase: {text.lower()}")
print(f"Replace: {text.replace('World', 'Python')}")
print(f"Split: {text.split(',')}")
print(f"Index of 'World': {text.index('World')}")


# 4. CONDITIONAL STATEMENTS
print("\n" + "="*50)
print("4. CONDITIONAL STATEMENTS")
print("="*50)

score = 85

if score >= 90:
    grade = "A"
elif score >= 80:
    grade = "B"
elif score >= 70:
    grade = "C"
elif score >= 60:
    grade = "D"
else:
    grade = "F"

print(f"Score: {score}, Grade: {grade}")


# 5. LOOPS
print("\n" + "="*50)
print("5. LOOPS")
print("="*50)

# For loop
print("For loop (1 to 5):")
for i in range(1, 6):
    print(f"  {i}", end=" ")
print()

# While loop
print("\nWhile loop (countdown from 5):")
count = 5
while count > 0:
    print(f"  {count}", end=" ")
    count -= 1
print()


# 6. LISTS
print("\n" + "="*50)
print("6. LISTS")
print("="*50)

fruits = ["apple", "banana", "cherry"]
print(f"Original list: {fruits}")

# Add items
fruits.append("orange")
print(f"After append: {fruits}")

# Remove items
fruits.remove("banana")
print(f"After remove: {fruits}")

# Access items
print(f"First item: {fruits[0]}")
print(f"Last item: {fruits[-1]}")

# Slice
print(f"First two items: {fruits[:2]}")


# 7. DICTIONARIES
print("\n" + "="*50)
print("7. DICTIONARIES")
print("="*50)

student = {
    "name": "Bob",
    "age": 22,
    "major": "Computer Science"
}

print(f"Student: {student}")
print(f"Name: {student['name']}")
print(f"Age: {student['age']}")

# Add new key
student["gpa"] = 3.8
print(f"After adding GPA: {student}")

# Get all keys
print(f"Keys: {list(student.keys())}")

# Get all values
print(f"Values: {list(student.values())}")


# 8. FUNCTIONS
print("\n" + "="*50)
print("8. FUNCTIONS")
print("="*50)

def greet(name):
    """Simple greeting function"""
    return f"Hello, {name}!"

def add_numbers(x, y):
    """Add two numbers"""
    return x + y

def is_even(number):
    """Check if a number is even"""
    return number % 2 == 0

print(greet("Alice"))
print(f"5 + 3 = {add_numbers(5, 3)}")
print(f"Is 10 even? {is_even(10)}")
print(f"Is 7 even? {is_even(7)}")


# 9. LIST COMPREHENSION
print("\n" + "="*50)
print("9. LIST COMPREHENSION")
print("="*50)

# Create a list of squares
squares = [x**2 for x in range(1, 6)]
print(f"Squares: {squares}")

# Filter even numbers
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
evens = [x for x in numbers if x % 2 == 0]
print(f"Even numbers: {evens}")


# 10. ERROR HANDLING
print("\n" + "="*50)
print("10. ERROR HANDLING")
print("="*50)

def divide(a, b):
    """Safely divide two numbers"""
    try:
        result = a / b
        return f"{a} / {b} = {result}"
    except ZeroDivisionError:
        return "Error: Cannot divide by zero!"
    except TypeError:
        return "Error: Please provide numbers!"

print(divide(10, 2))
print(divide(10, 0))
print(divide(10, "a"))


print("\n" + "="*50)
print("END OF BASICS DEMONSTRATION")
print("="*50)
