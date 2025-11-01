"""
Dice Rolling Simulator
Roll dice and see the results with ASCII art.
"""
import random

def get_dice_face(number):
    dice_faces = {
        1: [
            "┌─────────┐",
            "│         │",
            "│    ●    │",
            "│         │",
            "└─────────┘"
        ],
        2: [
            "┌─────────┐",
            "│  ●      │",
            "│         │",
            "│      ●  │",
            "└─────────┘"
        ],
        3: [
            "┌─────────┐",
            "│  ●      │",
            "│    ●    │",
            "│      ●  │",
            "└─────────┘"
        ],
        4: [
            "┌─────────┐",
            "│  ●   ●  │",
            "│         │",
            "│  ●   ●  │",
            "└─────────┘"
        ],
        5: [
            "┌─────────┐",
            "│  ●   ●  │",
            "│    ●    │",
            "│  ●   ●  │",
            "└─────────┘"
        ],
        6: [
            "┌─────────┐",
            "│  ●   ●  │",
            "│  ●   ●  │",
            "│  ●   ●  │",
            "└─────────┘"
        ]
    }
    return dice_faces[number]

def display_dice(dice_list):
    for i in range(5):
        for dice in dice_list:
            print(dice[i], end="  ")
        print()

def dice_simulator():
    print("=" * 50)
    print("Dice Rolling Simulator")
    print("=" * 50)
    
    while True:
        try:
            num_dice = input("\nHow many dice do you want to roll? (1-6, or 'quit' to exit): ")
            
            if num_dice.lower() == 'quit':
                print("Thanks for playing! Goodbye!")
                break
            
            num_dice = int(num_dice)
            
            if num_dice < 1 or num_dice > 6:
                print("Please enter a number between 1 and 6!")
                continue
            
            input("\nPress Enter to roll the dice...")
            
            rolls = [random.randint(1, 6) for _ in range(num_dice)]
            dice_faces = [get_dice_face(roll) for roll in rolls]
            
            print("\n🎲 Rolling the dice...\n")
            display_dice(dice_faces)
            
            print(f"\nResults: {rolls}")
            print(f"Total: {sum(rolls)}")
            
        except ValueError:
            print("Invalid input! Please enter a valid number.")

if __name__ == "__main__":
    dice_simulator()
