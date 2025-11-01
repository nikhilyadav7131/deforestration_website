"""
Python Beginner Project - Interactive Learning Menu
This project demonstrates basic Python concepts for beginners.
"""

def greet_user():
    """Simple function to greet the user"""
    name = input("What's your name? ")
    print(f"Hello, {name}! Welcome to Python Programming!")
    return name


def calculator():
    """Basic calculator demonstrating arithmetic operations"""
    print("\n=== Simple Calculator ===")
    try:
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))
        
        print(f"\n{num1} + {num2} = {num1 + num2}")
        print(f"{num1} - {num2} = {num1 - num2}")
        print(f"{num1} * {num2} = {num1 * num2}")
        if num2 != 0:
            print(f"{num1} / {num2} = {num1 / num2}")
        else:
            print("Cannot divide by zero!")
    except ValueError:
        print("Please enter valid numbers!")


def number_guessing_game():
    """Fun number guessing game"""
    import random
    
    print("\n=== Number Guessing Game ===")
    secret_number = random.randint(1, 100)
    attempts = 0
    max_attempts = 7
    
    print("I'm thinking of a number between 1 and 100.")
    print(f"You have {max_attempts} attempts to guess it!")
    
    while attempts < max_attempts:
        try:
            guess = int(input(f"\nAttempt {attempts + 1}/{max_attempts} - Enter your guess: "))
            attempts += 1
            
            if guess < secret_number:
                print("Too low! Try a higher number.")
            elif guess > secret_number:
                print("Too high! Try a lower number.")
            else:
                print(f"🎉 Congratulations! You guessed it in {attempts} attempts!")
                return
        except ValueError:
            print("Please enter a valid number!")
    
    print(f"\nGame Over! The number was {secret_number}")


def list_operations():
    """Demonstrates list operations"""
    print("\n=== Working with Lists ===")
    
    fruits = []
    print("Let's create a shopping list!")
    
    while True:
        fruit = input("Enter a fruit (or 'done' to finish): ").strip()
        if fruit.lower() == 'done':
            break
        if fruit:
            fruits.append(fruit)
            print(f"Added '{fruit}' to the list!")
    
    if fruits:
        print(f"\nYour shopping list has {len(fruits)} items:")
        for i, fruit in enumerate(fruits, 1):
            print(f"{i}. {fruit}")
        
        print(f"\nFirst item: {fruits[0]}")
        print(f"Last item: {fruits[-1]}")
        print(f"Sorted list: {sorted(fruits)}")
    else:
        print("Your list is empty!")


def word_counter():
    """Counts words and characters in a sentence"""
    print("\n=== Word Counter ===")
    
    text = input("Enter a sentence: ")
    
    word_count = len(text.split())
    char_count = len(text)
    char_count_no_spaces = len(text.replace(" ", ""))
    
    print(f"\nAnalysis:")
    print(f"Words: {word_count}")
    print(f"Characters (with spaces): {char_count}")
    print(f"Characters (without spaces): {char_count_no_spaces}")
    
    if text:
        print(f"First character: '{text[0]}'")
        print(f"Last character: '{text[-1]}'")
        print(f"Uppercase: {text.upper()}")
        print(f"Lowercase: {text.lower()}")


def display_menu():
    """Display the main menu"""
    print("\n" + "="*50)
    print("PYTHON BEGINNER PROJECT - INTERACTIVE MENU")
    print("="*50)
    print("1. Greet User")
    print("2. Calculator")
    print("3. Number Guessing Game")
    print("4. List Operations")
    print("5. Word Counter")
    print("6. Exit")
    print("="*50)


def main():
    """Main function to run the program"""
    print("Welcome to Python for Beginners!")
    print("This project demonstrates basic Python concepts.")
    
    while True:
        display_menu()
        choice = input("\nEnter your choice (1-6): ").strip()
        
        if choice == '1':
            greet_user()
        elif choice == '2':
            calculator()
        elif choice == '3':
            number_guessing_game()
        elif choice == '4':
            list_operations()
        elif choice == '5':
            word_counter()
        elif choice == '6':
            print("\nThank you for using Python Beginner Project!")
            print("Keep practicing and happy coding! 🐍")
            break
        else:
            print("\n❌ Invalid choice! Please enter a number between 1 and 6.")
        
        input("\nPress Enter to continue...")


if __name__ == "__main__":
    main()
