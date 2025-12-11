board = [" "] * 9

def show():
    print()
    print(board[0], "|", board[1], "|", board[2])
    print("--+---+--")
    print(board[3], "|", board[4], "|", board[5])
    print("--+---+--")
    print(board[6], "|", board[7], "|", board[8])
    print()

def win(m):
    c = [
        (0,1,2),(3,4,5),(6,7,8),
        (0,3,6),(1,4,7),(2,5,8),
        (0,4,8),(2,4,6)
    ]
    for a,b,c2 in c:
        if board[a] == m and board[b] == m and board[c2] == m:
            return True
    return False

def full():
    return all(x != " " for x in board)

turn = "X"

while True:
    show()
    pos = int(input(f"Player {turn}, enter position (1-9): ")) - 1
    if pos < 0 or pos > 8 or board[pos] != " ":
        print("Invalid move.")
        continue
    board[pos] = turn

    if win(turn):
        show()
        print(turn, "wins!")
        break

    if full():
        show()
        print("Draw")
        break

    turn = "O" if turn == "X" else "X
