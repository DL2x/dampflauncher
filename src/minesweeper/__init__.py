from minesweeper.gen import *
import sys

true = True
false = False



def main() -> None:

    cur_x = 0
    cur_y = 0

    size_x = 4
    size_y = 4
    mines = 2

    #board = [
    #    [[1, 0], [1, 0], [0, 0], [0, 0]],
    #    [[9, 0], [2, 0], [1, 0], [1, 0]],
    #    [[1, 0], [2, 0], [9, 0], [1, 0]],
    #    [[0, 0], [1, 0], [1, 0], [1, 0]]
    #]
    board = generate(size_x,size_y,mines)

    global spaces_left
    spaces_left = len(board)*len(board[0]) - mines

    print(show(board))
    while True: 
        board = reveal_field(board, int(input("X: ")), int(input("Y: ")), input("Action: ") == "flag")
        print(show(board))
        if spaces_left == 0: won()

def show(board):
    frame = ""
    for i in range(0, len(board)):
        for j in range(0,len(board[i])):
            if board[j][i][1] == 1:
                frame += " "+str(board[j][i][0])
            elif board[j][i][1] == 2:
                frame += "<|"
            else:
                frame += "[]"
        frame += "\n\r"
    return frame

def control():
    return

def lost():
    print("da war eine Mine, du hast verloren")
    sys.exit(1)

def won():
    print("du hast gewonnen!")
    sys.exit(1)

def reveal_field(board,x,y,action):
    global spaces_left

    if x < 0: return board
    if y < 0: return board
    if y >= len(board): return board
    if x >= len(board[y]): return board
    if board[x][y][1] == 1: return board
    if action:
        board[x][y][1] = 0 if board[x][y][1] == 2 else 2
        return board

    if board[x][y][1] == 2: return board
    if board[x][y][0] == 9: lost()

    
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
    
    spaces_left -= 1
    return board



if __name__ == "__main__":
    main()