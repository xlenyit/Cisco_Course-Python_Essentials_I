from random import randrange

def display_board(board):
    # The function accepts one parameter containing the board's current status
    # and prints it out to the console.
    print("+-------+-------+-------+")
    for row in range(size):
        print("|       |       |       |")
        print("|   ",end="")
        for col in range(size):
            print(board[row][col],end="   |   ")
        print("\n|       |       |       |")
        print("+-------+-------+-------+")
    


def enter_move(board):
    # The function accepts the board's current status, asks the user about their move, 
    # checks the input, and updates the board according to the user's decision.
    valid = False
    while valid ==False :
        print("Choose a row:")
        row=int(input())
        print("Choose a column:")
        col=int(input())
        empty_cells=make_list_of_free_fields(board)
        if([row,col] in empty_cells):
            print("Valid cell!")
            board[row][col]= "O"
            valid = True
        else:
            print("That cell is already filled!")
            valid = False
    display_board(board)

def make_list_of_free_fields(board):
    # The function browses the board and builds a list of all the free squares; 
    # the list consists of tuples, while each tuple is a pair of row and column numbers. 
    empty_cells = []
    for i in range(len(board)):
        for j in range(len(board)):
            if("X" not in str(board[i][j]) and "O" not in str(board[i][j])):
                
                empty_cells.append([i,j])
    print(empty_cells)
    return(empty_cells)
            
  
def victory_for(board, sign):
    # The function analyzes the board's status in order to check if 
    # the player using 'O's or 'X's has won the game
   
        
        for i in range(len(board)):
                for j in range(len(board)):
                    if((board[i][j] == board[i][j+1] and  board[i][j] == board[i][j-1]) or
                       (board[i][j] == board[i+1][j] and  board[i][j] == board[i-1][j]) or
                       (board[i][j] == board[i+1][j+1] and  board[i][j] == board[i-1][j-1])):
                        return sign
                    else: return False
                    
                   
def draw_move(board):
    # The function draws the computer's move and updates the board.
    empty_cells=make_list_of_free_fields(board)
    if ([1,1] in empty_cells):
        board[1][1]= "X"
    else:
        row=int(randrange(len(board)))
        col=int(randrange(len(board)))
        print(str(board[row][col]))
        while "X" in str(board[row][col]) or "O" in str(board[row][col]): 
            row=int(randrange(len(board)))
            col=int(randrange(len(board)))
        board[row][col]= "X"
    display_board(board)



print("START")

board = []
size = 3
for row in range(size):
        fila = []
        for col in range(size):
            fila.append((row*size)+col+1)
            
        
        board.append(fila)

display_board(board)

finished = False
while finished == False:    
    print("MACHINE Goes")
    draw_move(board)
    if victory_for(board, "X") != False:
        print("Machine won")
        finished = True
    print("you go")
    enter_move(board)
    if victory_for(board, "O") != False:
            print("You won!")
            finished = True
