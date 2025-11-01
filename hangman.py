"""
Hangman Game
Guess the word letter by letter before running out of attempts.
"""
import random

def display_hangman(attempts):
    stages = [
        """
           --------
           |      |
           |      O
           |     \\|/
           |      |
           |     / \\
           -
        """,
        """
           --------
           |      |
           |      O
           |     \\|/
           |      |
           |     / 
           -
        """,
        """
           --------
           |      |
           |      O
           |     \\|/
           |      |
           |      
           -
        """,
        """
           --------
           |      |
           |      O
           |     \\|
           |      |
           |     
           -
        """,
        """
           --------
           |      |
           |      O
           |      |
           |      |
           |     
           -
        """,
        """
           --------
           |      |
           |      O
           |    
           |      
           |     
           -
        """,
        """
           --------
           |      |
           |      
           |    
           |      
           |     
           -
        """
    ]
    return stages[attempts]

def hangman():
    print("=" * 50)
    print("Welcome to Hangman!")
    print("=" * 50)
    
    words = [
        'python', 'programming', 'computer', 'algorithm', 'function',
        'variable', 'keyboard', 'monitor', 'software', 'hardware',
        'internet', 'database', 'network', 'security', 'developer'
    ]
    
    word = random.choice(words).lower()
    guessed_letters = set()
    attempts_left = 6
    
    print("\nGuess the word, one letter at a time!")
    print(f"The word has {len(word)} letters.\n")
    
    while attempts_left > 0:
        print(display_hangman(attempts_left))
        
        # Display current word state
        display_word = ''.join([letter if letter in guessed_letters else '_' for letter in word])
        print(f"\nWord: {' '.join(display_word)}")
        print(f"Attempts left: {attempts_left}")
        print(f"Guessed letters: {', '.join(sorted(guessed_letters)) if guessed_letters else 'None'}")
        
        # Check if won
        if '_' not in display_word:
            print(f"\n🎉 Congratulations! You guessed the word: {word.upper()}")
            return
        
        # Get player input
        guess = input("\nGuess a letter: ").lower()
        
        if len(guess) != 1 or not guess.isalpha():
            print("Please enter a single letter!")
            continue
        
        if guess in guessed_letters:
            print("You already guessed that letter!")
            continue
        
        guessed_letters.add(guess)
        
        if guess in word:
            print(f"✓ Good guess! '{guess}' is in the word.")
        else:
            print(f"✗ Sorry! '{guess}' is not in the word.")
            attempts_left -= 1
    
    print(display_hangman(0))
    print(f"\n😞 Game Over! The word was: {word.upper()}")

if __name__ == "__main__":
    hangman()
    
    while True:
        play_again = input("\nDo you want to play again? (yes/no): ").lower()
        if play_again in ['yes', 'y']:
            print("\n")
            hangman()
        else:
            print("Thanks for playing! Goodbye!")
            break
