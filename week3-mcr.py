def is_win(game):
    SIZE = 3
    # Check rows
    for i in range(SIZE):
        if game[i][0] == game[i][1] == game[i][2] and game[i][0] != ' ':
            return True
    # Check columns
    for j in range(SIZE):
        if game[0][j] == game[1][j] == game[2][j] and game[0][j] != ' ':
            return True
    # Diagonals
    if game[0][0] == game[1][1] == game[2][2] and game[0][0] != ' ':
        return True
    if game[0][2] == game[1][1] == game[2][0] and game[0][2] != ' ':
        return True
    return False

def main():
    game = [[' ' for _ in range(3)] for _ in range(3)]  # Tic-tac-toe board
    player1 = 'X'
    player2 = 'O'
    turn = False  # False for player 1's turn, True for player 2's turn. Player 1 first.
    print("X = Player 1")
    print("O = Player 2")
    for n in range(9):
        turn = not turn  # Switch turns
        if not turn:
            print("Player 1: ", end="")
        else:
            print("Player 2: ", end="")
        print("Which cell to mark? i:[1..3], j:[1..3]: ")
        while True:
            try:
                i, j = map(int, input().split())
                i -= 1
                j -= 1
                if i < 0 or i >= 3 or j < 0 or j >= 3:
                    print("Invalid input! Row and column must be between 1 and 3. Try again.")
                    continue
                if game[i][j] != ' ':
                    print("Cell already taken! Choose another one.")
                    continue
                break
            except ValueError:
                print("Please enter two integers separated by space.")


        if is_win(game):
            print("Win!")
            for row in game:
                print(" ".join(row))
            break  # Terminate the game

        if n == 8:  # 所有格子填满
            print("Tie!")
            for row in game:
                print(" ".join(row))
            break  # 必须 break，否则会继续执行但无法输入
        
        
        # Show the game board
        for row in game:
            print(" ".join(row))

if __name__ == "__main__":
    main()
