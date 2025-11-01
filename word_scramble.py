"""
Word Scramble Game
Unscramble the letters to form the correct word.
"""
import random

def word_scramble():
    print("=" * 50)
    print("Word Scramble Game!")
    print("=" * 50)
    
    words = {
        'python': 'A popular programming language',
        'computer': 'An electronic device for processing data',
        'keyboard': 'Input device with keys',
        'algorithm': 'Step-by-step procedure for solving a problem',
        'function': 'A reusable block of code',
        'variable': 'A container for storing data',
        'internet': 'Global network of computers',
        'software': 'Programs and applications',
        'database': 'Organized collection of data',
        'network': 'Connected group of computers',
        'programming': 'Writing code for computers',
        'developer': 'Person who writes code',
        'application': 'Software program for users',
        'interface': 'Point of interaction between systems',
        'security': 'Protection against threats'
    }
    
    score = 0
    rounds = 5
    
    print(f"\nUnscramble {rounds} words to win!")
    print("Type 'hint' for a clue or 'skip' to skip the word.\n")
    input("Press Enter to start...")
    
    word_list = random.sample(list(words.items()), rounds)
    
    for i, (word, hint) in enumerate(word_list, 1):
        scrambled = ''.join(random.sample(word, len(word)))
        
        # Make sure scrambled word is different from original
        while scrambled == word and len(word) > 1:
            scrambled = ''.join(random.sample(word, len(word)))
        
        print("\n" + "=" * 50)
        print(f"Round {i}/{rounds}")
        print("=" * 50)
        print(f"\nScrambled word: {scrambled.upper()}")
        print(f"Length: {len(word)} letters")
        
        hint_used = False
        attempts = 3
        
        while attempts > 0:
            guess = input(f"\nYour guess ({attempts} attempts left): ").lower().strip()
            
            if guess == 'hint':
                if not hint_used:
                    print(f"💡 Hint: {hint}")
                    hint_used = True
                else:
                    print("You already used the hint!")
                continue
            
            if guess == 'skip':
                print(f"Skipped! The word was: {word.upper()}")
                break
            
            if guess == word:
                points = 3 if not hint_used else 2
                print(f"✓ Correct! +{points} points 🎉")
                score += points
                break
            else:
                attempts -= 1
                if attempts > 0:
                    print(f"✗ Wrong! Try again.")
                else:
                    print(f"✗ Out of attempts! The word was: {word.upper()}")
    
    print("\n" + "=" * 50)
    print("Game Over!")
    print("=" * 50)
    print(f"\nFinal Score: {score}/{rounds * 3}")
    
    percentage = (score / (rounds * 3)) * 100
    
    if percentage >= 80:
        print("🏆 Outstanding!")
    elif percentage >= 60:
        print("🌟 Great job!")
    elif percentage >= 40:
        print("👍 Good effort!")
    else:
        print("💪 Keep practicing!")

if __name__ == "__main__":
    word_scramble()
    
    while True:
        play_again = input("\nDo you want to play again? (yes/no): ").lower()
        if play_again in ['yes', 'y']:
            print("\n")
            word_scramble()
        else:
            print("Thanks for playing! Goodbye!")
            break
