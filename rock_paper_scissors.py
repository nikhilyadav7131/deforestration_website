"""
Rock, Paper, Scissors Game
Classic game against the computer.
"""
import random

def rock_paper_scissors():
    print("=" * 50)
    print("Rock, Paper, Scissors Game!")
    print("=" * 50)
    
    choices = ['rock', 'paper', 'scissors']
    player_score = 0
    computer_score = 0
    rounds = 0
    
    print("\nRules:")
    print("- Rock beats Scissors")
    print("- Scissors beats Paper")
    print("- Paper beats Rock")
    print("\nType 'quit' to exit the game\n")
    
    while True:
        print(f"\nScore - You: {player_score} | Computer: {computer_score}")
        player_choice = input("\nEnter your choice (rock/paper/scissors): ").lower()
        
        if player_choice == 'quit':
            break
        
        if player_choice not in choices:
            print("Invalid choice! Please choose rock, paper, or scissors.")
            continue
        
        computer_choice = random.choice(choices)
        rounds += 1
        
        print(f"\nRound {rounds}:")
        print(f"You chose: {player_choice}")
        print(f"Computer chose: {computer_choice}")
        
        if player_choice == computer_choice:
            print("It's a tie!")
        elif (player_choice == 'rock' and computer_choice == 'scissors') or \
             (player_choice == 'scissors' and computer_choice == 'paper') or \
             (player_choice == 'paper' and computer_choice == 'rock'):
            print("🎉 You win this round!")
            player_score += 1
        else:
            print("😞 Computer wins this round!")
            computer_score += 1
    
    print("\n" + "=" * 50)
    print("Game Over!")
    print(f"Final Score - You: {player_score} | Computer: {computer_score}")
    
    if player_score > computer_score:
        print("🏆 You are the overall winner!")
    elif computer_score > player_score:
        print("Computer is the overall winner!")
    else:
        print("It's a tie overall!")
    print("=" * 50)

if __name__ == "__main__":
    rock_paper_scissors()
