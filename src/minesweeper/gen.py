from random import randint

mines = 4
len_x = 4 #+1
len_y = 4 #+1

board = [
        [[0, 0], [0, 0], [0, 0], [0, 0]],
        [[0, 0], [0, 0], [0, 0], [0, 0]],
        [[0, 0], [0, 0], [0, 0], [0, 0]],
        [[0, 0], [0, 0], [0, 0], [0, 0]],
    ]

def random_px(board):
        x = randint(0,len(board)-1)
        y = randint(0,len(board[0])-1)
        if board[x][y][0] == 9:
            random_px(board)
            
        else:
            board[x][y][0] = 9
        return board

def check_mine(x,y,board):
    connected_mine = 0

    for i,j in ((1,1),(0,1),(-1,1),(1,0),(-1,0),(1,-1),(0,-1),(-1,-1)):
            if x+i < 0: continue
            if y+j < 0: continue
            if x+i >= len(board): continue
            if y+j >= len(board[y]): continue
            if board[x+i][y+j][0] == 9:
                connected_mine += 1
    return connected_mine

def generate(mines,board):
    for i in range(mines): #loop for mines
        random_px(board)

    for i in range(len(board)):
         for j in range(len(board[0])):
            if board[i][j][0] == 9:
                   continue
            else: 
                   board[i][j][0] = check_mine(i,j,board)
                   
    return board





def show(board):
    for i in range(0, len(board)):
        for j in range(0,len(board[i])):
                print(" "+str(board[j][i][0]),end="")
        print()



board = generate(mines,board)
show(board)


"""
 try:
        if board[x+1][y+1][0] == 9:
            connected_mine += 1
    except:
         None
    try:
        if board[x][y+1][0] == 9:
            connected_mine += 1
    except:
         None
    try:     
        if board[x-1][y+1][0] == 9:
            connected_mine += 1
    except:
        None
    try:
        if board[x+1][y][0] == 9:
            connected_mine += 1
    except:
        None
    try:
        if board[x-1][y][0] == 9:
            connected_mine += 1
    except:
        None
    try:
        if board[x+1][y-1][0] == 9:
            connected_mine += 1
    except:
        None
    try:
        if board[x][y-1][0] == 9:
            connected_mine += 1
    except:
        None
    try:
        if board[x-1][y-1][0] == 9:
            connected_mine += 1
    except:
        None
"""