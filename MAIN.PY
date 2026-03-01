import random
from colorama import init, Fore, Style
init(autoreset=True)

def display(board):
    def c(x):
        colors = {'X': Fore.RED, 'O': Fore.BLUE}
        return colors.get(x, Fore.YELLOW) + x + Style.RESET_ALL

    print()
    for i in range(0, 9, 3):
        print(f" {c(board[i])} | {c(board[i+1])} | {c(board[i+2])}")
        if i < 6:
            print(Fore.CYAN + "---+---+---")
    print()

def win(board, s):
    combos = [(0,1,2),(3,4,5),(6,7,8),
              (0,3,6),(1,4,7),(2,5,8),
              (0,4,8),(2,4,6)]
    return any(board[a]==board[b]==board[c]==s for a,b,c in combos)

def full(board):
    return all(not x.isdigit() for x in board)

def move(board, s):
    while True:
        try:
            m = int(input("Enter move (1-9): ")) - 1
            if 0 <= m < 9 and board[m].isdigit():
                board[m] = s
                break
        except:
            pass
        print("Invalid move!")

def ai(board, ai_s, pl_s):
    for s in [ai_s, pl_s]:  # try win, then block
        for i in range(9):
            if board[i].isdigit():
                copy = board[:]
                copy[i] = s
                if win(copy, s):
                    board[i] = ai_s
                    return
    board[random.choice([i for i in range(9) if board[i].isdigit()])] = ai_s

def game():
    print("Welcome to Tic-Tac-Toe!")
    name = input("Enter your name: ")
    while True:
        board = [str(i) for i in range(1,10)]
        player = input("Choose X or O: ").upper()
        while player not in ['X','O']:
            player = input("Choose X or O: ").upper()
        ai_s = 'O' if player=='X' else 'X'
        turn = 'player'

        while True:
            display(board)
            if turn == 'player':
                move(board, player)
                if win(board, player):
                    display(board)
                    print(f"🎉 {name} wins!")
                    break
                turn = 'ai'
            else:
                ai(board, ai_s, player)
                if win(board, ai_s):
                    display(board)
                    print("AI wins!")
                    break
                turn = 'player'

            if full(board):
                display(board)
                print("It's a tie!")
                break

        if input("Play again? (yes/no): ").lower() != 'yes':
            print("Thanks for playing!")
            break

if __name__ == "__main__":
    game()