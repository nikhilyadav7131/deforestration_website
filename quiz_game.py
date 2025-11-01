"""
Quiz Game
Test your knowledge with multiple choice questions.
"""
import random

def quiz_game():
    print("=" * 50)
    print("Welcome to the Quiz Game!")
    print("=" * 50)
    
    questions = [
        {
            "question": "What is the capital of France?",
            "options": ["A) London", "B) Berlin", "C) Paris", "D) Madrid"],
            "answer": "C"
        },
        {
            "question": "Which planet is known as the Red Planet?",
            "options": ["A) Venus", "B) Mars", "C) Jupiter", "D) Saturn"],
            "answer": "B"
        },
        {
            "question": "What is 2 + 2?",
            "options": ["A) 3", "B) 4", "C) 5", "D) 6"],
            "answer": "B"
        },
        {
            "question": "Who wrote 'Romeo and Juliet'?",
            "options": ["A) Charles Dickens", "B) Mark Twain", "C) William Shakespeare", "D) Jane Austen"],
            "answer": "C"
        },
        {
            "question": "What is the largest ocean on Earth?",
            "options": ["A) Atlantic Ocean", "B) Indian Ocean", "C) Arctic Ocean", "D) Pacific Ocean"],
            "answer": "D"
        },
        {
            "question": "Which programming language is known for its use in web development?",
            "options": ["A) Python", "B) JavaScript", "C) C++", "D) Java"],
            "answer": "B"
        },
        {
            "question": "What is the smallest prime number?",
            "options": ["A) 0", "B) 1", "C) 2", "D) 3"],
            "answer": "C"
        },
        {
            "question": "How many continents are there?",
            "options": ["A) 5", "B) 6", "C) 7", "D) 8"],
            "answer": "C"
        }
    ]
    
    random.shuffle(questions)
    score = 0
    total_questions = len(questions)
    
    print(f"\nYou will be asked {total_questions} questions.")
    print("Choose the correct answer (A, B, C, or D)\n")
    input("Press Enter to start...")
    
    for i, q in enumerate(questions, 1):
        print("\n" + "=" * 50)
        print(f"Question {i}/{total_questions}")
        print("=" * 50)
        print(f"\n{q['question']}\n")
        
        for option in q['options']:
            print(option)
        
        while True:
            answer = input("\nYour answer: ").upper().strip()
            
            if answer in ['A', 'B', 'C', 'D']:
                break
            else:
                print("Invalid input! Please enter A, B, C, or D.")
        
        if answer == q['answer']:
            print("✓ Correct! 🎉")
            score += 1
        else:
            correct_option = [opt for opt in q['options'] if opt.startswith(q['answer'])][0]
            print(f"✗ Wrong! The correct answer was: {correct_option}")
    
    print("\n" + "=" * 50)
    print("Quiz Complete!")
    print("=" * 50)
    print(f"\nYour Score: {score}/{total_questions}")
    
    percentage = (score / total_questions) * 100
    print(f"Percentage: {percentage:.1f}%")
    
    if percentage == 100:
        print("🏆 Perfect score! You're a genius!")
    elif percentage >= 80:
        print("🌟 Excellent work!")
    elif percentage >= 60:
        print("👍 Good job!")
    elif percentage >= 40:
        print("📚 Not bad, but keep studying!")
    else:
        print("💪 Keep practicing!")

if __name__ == "__main__":
    quiz_game()
    
    while True:
        play_again = input("\nDo you want to play again? (yes/no): ").lower()
        if play_again in ['yes', 'y']:
            print("\n")
            quiz_game()
        else:
            print("Thanks for playing! Goodbye!")
            break
