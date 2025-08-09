board = ['']*9

def print_board():
    for i in range(3):
        print(board[i*3], "|" , board[i*3+1],"|", board[i*3+2])

def check_winner(player):
    win_pos = [(0,1,2),(3,4,5),(6,7,8),(0,3,6),(1,4,7),(2,5,8),(0,4,8),(2,4,6)]
    return any (all(board[i] == player for i in pos) for pos in win_pos)

turn = 'X'
for _ in range(9):
    print_board()
    move = int(input(f"{turn}'s move (0-8):"))
    if board [move] == '' :
        board [move] = turn
        if check_winner(turn):
            print_board()
            print(f"{turn} wins!")
            break
        turn = 'O' if turn == 'X' else 'X'

    else:
      print("Invalid move")         

else:
    print("It's draw!")
