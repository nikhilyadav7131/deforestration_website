"""
Tic Tac Toe Game
Play against another player on the same computer.
"""

def print_board(board):
    print("\n")
    print(f" {board[0]} | {board[1]} | {board[2]} ")
    print("---+---+---")
    print(f" {board[3]} | {board[4]} | {board[5]} ")
    print("---+---+---")
    print(f" {board[6]} | {board[7]} | {board[8]} ")
    print("\n")

def check_winner(board, player):
    # Check rows
    for i in range(0, 9, 3):
        if board[i] == board[i+1] == board[i+2] == player:
            return True
    
    # Check columns
    for i in range(3):
        if board[i] == board[i+3] == board[i+6] == player:
            return True
    
    # Check diagonals
    if board[0] == board[4] == board[8] == player:
        return True
    if board[2] == board[4] == board[6] == player:
        return True
    
    return False

def is_board_full(board):
    return all(cell in ['X', 'O'] for cell in board)

def tic_tac_toe():
    print("=" * 50)
    print("Tic Tac Toe Game!")
    print("=" * 50)
    
    board = ['1', '2', '3', '4', '5', '6', '7', '8', '9']
    current_player = 'X'
    
    print("\nPositions on the board:")
    print_board(board)
    
    print("Player 1: X")
    print("Player 2: O")
    print("\nLet's start!\n")
    
    while True:
        print(f"Player {current_player}'s turn")
        print_board(board)
        
        try:
            position = int(input(f"Enter position (1-9): "))
            
            if position < 1 or position > 9:
                print("Invalid position! Choose between 1-9.")
                continue
            
            if board[position - 1] in ['X', 'O']:
                print("That position is already taken!")
                continue
            
            board[position - 1] = current_player
            
            if check_winner(board, current_player):
                print_board(board)
                print(f"🎉 Player {current_player} wins!")
                break
            
            if is_board_full(board):
                print_board(board)
                print("It's a tie! The board is full.")
                break
            
            current_player = 'O' if current_player == 'X' else 'X'
        
        except ValueError:
            print("Invalid input! Please enter a number between 1-9.")

if __name__ == "__main__":
    tic_tac_toe()
    
    while True:
        play_again = input("\nDo you want to play again? (yes/no): ").lower()
        if play_again in ['yes', 'y']:
            print("\n")
            tic_tac_toe()
        else:
            print("Thanks for playing! Goodbye!")
            break
