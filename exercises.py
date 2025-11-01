"""
Python Exercises for Beginners
Practice these exercises to improve your Python skills!
"""

# Exercise 1: Variables and Data Types
def exercise_1():
    """
    Exercise 1: Create variables of different types
    
    Task: Create variables for:
    - Your name (string)
    - Your age (integer)
    - Your height in meters (float)
    - Whether you like Python (boolean)
    
    Then print them all!
    """
    print("=== Exercise 1: Variables and Data Types ===")
    
    # TODO: Create your variables here
    name = "Alice"
    age = 25
    height = 1.75
    likes_python = True
    
    # Print the variables
    print(f"Name: {name} (type: {type(name).__name__})")
    print(f"Age: {age} (type: {type(age).__name__})")
    print(f"Height: {height}m (type: {type(height).__name__})")
    print(f"Likes Python: {likes_python} (type: {type(likes_python).__name__})")


# Exercise 2: Conditional Statements
def exercise_2():
    """
    Exercise 2: Check if a number is positive, negative, or zero
    
    Task: Write a function that takes a number and prints whether it's
    positive, negative, or zero.
    """
    print("\n=== Exercise 2: Conditional Statements ===")
    
    def check_number(num):
        if num > 0:
            print(f"{num} is positive")
        elif num < 0:
            print(f"{num} is negative")
        else:
            print(f"{num} is zero")
    
    # Test the function
    check_number(10)
    check_number(-5)
    check_number(0)


# Exercise 3: Loops
def exercise_3():
    """
    Exercise 3: Print multiplication table
    
    Task: Print the multiplication table for a given number (1-10)
    """
    print("\n=== Exercise 3: Loops ===")
    
    number = 5
    print(f"Multiplication table for {number}:")
    
    for i in range(1, 11):
        result = number * i
        print(f"{number} x {i} = {result}")


# Exercise 4: Lists
def exercise_4():
    """
    Exercise 4: Working with lists
    
    Task: Create a list of numbers and perform various operations
    """
    print("\n=== Exercise 4: Lists ===")
    
    numbers = [10, 25, 5, 40, 15, 30, 20]
    
    print(f"Original list: {numbers}")
    print(f"Length: {len(numbers)}")
    print(f"Sum: {sum(numbers)}")
    print(f"Average: {sum(numbers) / len(numbers):.2f}")
    print(f"Maximum: {max(numbers)}")
    print(f"Minimum: {min(numbers)}")
    print(f"Sorted: {sorted(numbers)}")


# Exercise 5: Functions
def exercise_5():
    """
    Exercise 5: Create a function to check if a number is even or odd
    
    Task: Write a function that returns True if a number is even, False if odd
    """
    print("\n=== Exercise 5: Functions ===")
    
    def is_even(num):
        return num % 2 == 0
    
    # Test the function
    test_numbers = [2, 7, 10, 15, 20]
    for num in test_numbers:
        if is_even(num):
            print(f"{num} is even")
        else:
            print(f"{num} is odd")


# Exercise 6: Dictionaries
def exercise_6():
    """
    Exercise 6: Working with dictionaries
    
    Task: Create a dictionary to store student information
    """
    print("\n=== Exercise 6: Dictionaries ===")
    
    student = {
        "name": "John Doe",
        "age": 20,
        "grade": "A",
        "subjects": ["Math", "Science", "English"]
    }
    
    print("Student Information:")
    for key, value in student.items():
        print(f"{key.capitalize()}: {value}")
    
    # Add a new key
    student["email"] = "john@example.com"
    print(f"\nAdded email: {student['email']}")


# Exercise 7: String Manipulation
def exercise_7():
    """
    Exercise 7: String operations
    
    Task: Perform various string operations
    """
    print("\n=== Exercise 7: String Manipulation ===")
    
    text = "Python Programming is Fun!"
    
    print(f"Original: {text}")
    print(f"Uppercase: {text.upper()}")
    print(f"Lowercase: {text.lower()}")
    print(f"Length: {len(text)}")
    print(f"Starts with 'Python': {text.startswith('Python')}")
    print(f"Ends with 'Fun!': {text.endswith('Fun!')}")
    print(f"Replace 'Fun' with 'Awesome': {text.replace('Fun', 'Awesome')}")
    print(f"Split into words: {text.split()}")


# Exercise 8: List Comprehension
def exercise_8():
    """
    Exercise 8: List comprehension
    
    Task: Create lists using list comprehension
    """
    print("\n=== Exercise 8: List Comprehension ===")
    
    # Squares of numbers 1-10
    squares = [x**2 for x in range(1, 11)]
    print(f"Squares: {squares}")
    
    # Even numbers from 1-20
    evens = [x for x in range(1, 21) if x % 2 == 0]
    print(f"Even numbers: {evens}")
    
    # Convert temperatures from Celsius to Fahrenheit
    celsius = [0, 10, 20, 30, 40]
    fahrenheit = [(c * 9/5) + 32 for c in celsius]
    print(f"Celsius: {celsius}")
    print(f"Fahrenheit: {fahrenheit}")


def run_all_exercises():
    """Run all exercises"""
    print("PYTHON EXERCISES FOR BEGINNERS")
    print("="*50)
    
    exercise_1()
    exercise_2()
    exercise_3()
    exercise_4()
    exercise_5()
    exercise_6()
    exercise_7()
    exercise_8()
    
    print("\n" + "="*50)
    print("Great job! You've completed all exercises!")
    print("Try modifying the code to practice more!")


if __name__ == "__main__":
    run_all_exercises()
