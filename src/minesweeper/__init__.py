from minesweeper.gen import *
import sys

true = True
false = False


def main() -> None:
    #board = [
    #    [[1, 0], [1, 0], [0, 0], [0, 0]],
    #    [[9, 0], [2, 0], [1, 0], [1, 0]],
    #    [[1, 0], [2, 0], [9, 0], [1, 0]],
    #    [[0, 0], [1, 0], [1, 0], [1, 0]],
    #]
    board = generate(4,4,2)
    show(board)
    while True: 
        board = reveal_field(board, int(input("X: ")), int(input("Y: ")), input("Action: ") == "flag")
        show(board)

def show(board):
    for i in range(0, len(board)):
        for j in range(0,len(board[i])):
            if board[j][i][1] == 1:
                print(" "+str(board[j][i][0]),end="")
            elif board[j][i][1] == 2:
                print("<|",end="")
            else:
                print("[]",end="")
        print()

def control():
    return

def end():
    print("da war eine Mine, du hast verloren")
    sys.exit(1)

def reveal_field(board,x,y,action):
    if x < 0: return board
    if y < 0: return board
    if y >= len(board): return board
    if x >= len(board[y]): return board
    if board[x][y][1] == 1: return board
    if action:
        print(board[x][y][1])
        print(action)
        board[x][y][1] = 0 if board[x][y][1] == 2 else 2
        action = not action
        return board

    if board[x][y][1] == 2: return board
    if board[x][y][0] == 9: end()

    
    #print(x,y)
    
    board[x][y][1] = 1
    if board[x][y][0] == 0:
        board = reveal_field(board,x+1,y+1,false)
        board = reveal_field(board,x  ,y+1,false)
        board = reveal_field(board,x-1,y+1,false)
        board = reveal_field(board,x+1,y  ,false)
        board = reveal_field(board,x-1,y  ,false)
        board = reveal_field(board,x+1,y-1,false)
        board = reveal_field(board,x  ,y-1,false)
        board = reveal_field(board,x-1,y-1,false)
    return board



if __name__ == "__main__":
    main()