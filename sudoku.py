import os
def clear_term():
    os.system('cls' if os.name == 'nt' else 'clear')

#blanksudokuBoard = [
#    [ 0 , 0 , 0 , 0 , 0 , 0 , 0 , 0 , 0 ], #row 1
               #|           |
#    [ 0 , 0 , 0 , 0 , 0 , 0 , 0 , 0 , 0 ], #row 2
               #|           |
#    [ 0 , 0 , 0 , 0 , 0 , 0 , 0 , 0 , 0 ], #row 3
#---------------|-----------|----------------------
#    [ 0 , 0 , 0 , 0 , 0 , 0 , 0 , 0 , 0 ], #row 4
               #|           |
#    [ 0 , 0 , 0 , 0 , 0 , 0 , 0 , 0 , 0 ], #row 5
               #|           |
#    [ 0 , 0 , 0 , 0 , 0 , 0 , 0 , 0 , 0 ], #row 6
#---------------|-----------|----------------------
#    [ 0 , 0 , 0 , 0 , 0 , 0 , 0 , 0 , 0 ], #row 7
               #|           |
#    [ 0 , 0 , 0 , 0 , 0 , 0 , 0 , 0 , 0 ], #row 8
               #|           |
#    [ 0 , 0 , 0 , 0 , 0 , 0 , 0 , 0 , 0 ]  #row 9
               #|           |
#]
FILLEDsudokuBoard = [#|           |
    [0, 0, 0, 0, 0, 0, 0, 3, 0],
    [0, 4, 0, 6, 8, 7, 0, 0, 0],
    [0, 0, 0, 0, 1, 0, 0, 7, 0],
    [0, 0, 0, 3, 4, 0, 0, 0, 0],
    [8, 0, 0, 0, 0, 0, 0, 0, 4],
    [4, 0, 3, 0, 0, 0, 0, 6, 5],
    [0, 0, 5, 4, 0, 0, 0, 0, 0],
    [0, 0, 0, 1, 6, 0, 0, 8, 0],
    [0, 1, 9, 0, 3, 8, 7, 0, 0]
               #|           |
]
sudokuBoard = [
    [ 0 , 0 , 0 , 0 , 0 , 0 , 0 , 0 , 0 ], #row 1
               #|           |
    [ 0 , 0 , 0 , 0 , 0 , 0 , 0 , 0 , 0 ], #row 2
               #|           |
    [ 0 , 0 , 0 , 0 , 0 , 0 , 0 , 0 , 0 ], #row 3
#---------------|-----------|----------------------
    [ 0 , 0 , 0 , 0 , 0 , 0 , 0 , 0 , 0 ], #row 4
               #|           |
    [ 0 , 0 , 0 , 0 , 0 , 0 , 0 , 0 , 0 ], #row 5
               #|           |
    [ 0 , 0 , 0 , 0 , 0 , 0 , 0 , 0 , 0 ], #row 6
#---------------|-----------|----------------------
    [ 0 , 0 , 0 , 0 , 0 , 0 , 0 , 0 , 0 ], #row 7
               #|           |
    [ 0 , 0 , 0 , 0 , 0 , 0 , 0 , 0 , 0 ], #row 8
               #|           |
    [ 0 , 0 , 0 , 0 , 0 , 0 , 0 , 0 , 0 ]  #row 9
               #|           |
]
def boards(choice):
    blankBoard = [
    [0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0]
    ]
    easyBoard = [
    [0, 5, 8, 0, 3, 0, 0, 2, 0],
    [4, 0, 2, 0, 0, 0, 9, 0, 5],
    [0, 0, 7, 0, 0, 0, 6, 8, 0],
    [2, 9, 0, 0, 5, 4, 0, 7, 0],
    [5, 0, 0, 0, 6, 2, 0, 0, 0],
    [0, 0, 3, 8, 1, 0, 2, 5, 0],
    [1, 0, 9, 0, 0, 3, 0, 6, 4],
    [8, 6, 5, 4, 9, 0, 1, 3, 0],
    [0, 7, 0, 0, 0, 6, 0, 0, 0]
    ]
    hardBoard = [
    [0, 4, 0, 0, 5, 7, 8, 0, 1],
    [0, 0, 5, 0, 0, 0, 6, 0, 2],
    [7, 2, 0, 0, 0, 0, 0, 4, 0],
    [6, 0, 4, 0, 0, 0, 0, 0, 7],
    [0, 1, 0, 0, 0, 5, 3, 0, 0],
    [3, 5, 7, 0, 0, 6, 0, 8, 0],
    [0, 7, 0, 5, 0, 0, 0, 0, 0],
    [0, 0, 9, 0, 7, 0, 0, 0, 5],
    [0, 8, 0, 0, 2, 9, 0, 0, 0]
    ]
    extremeBoard = [
    [0, 0, 0, 0, 0, 6, 3, 0, 0],
    [0, 6, 8, 0, 0, 7, 0, 0, 2],
    [0, 1, 0, 0, 0, 8, 5, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 8, 0, 0, 5, 0, 2, 0, 0],
    [0, 4, 0, 0, 0, 1, 0, 7, 0],
    [4, 0, 0, 0, 1, 0, 0, 0, 3],
    [6, 0, 3, 0, 0, 0, 0, 0, 0],
    [0, 2, 0, 0, 9, 0, 4, 0, 0]
    ]
    if(choice == "2"):
        return(easyBoard)
    elif(choice == "3"):
        return(hardBoard)
    elif(choice == "4"):
        return(extremeBoard)
    else:
        print("Something has gone terribly wrong.")


def printBoard(sB):
    print(f"|-------+-------+-------|")
    print(f"| {sB[0][0]} {sB[0][1]} {sB[0][2]} | {sB[0][3]} {sB[0][4]} {sB[0][5]} | {sB[0][6]} {sB[0][7]} {sB[0][8]} |")
    print(f"| {sB[1][0]} {sB[1][1]} {sB[1][2]} | {sB[1][3]} {sB[1][4]} {sB[1][5]} | {sB[1][6]} {sB[1][7]} {sB[1][8]} |")
    print(f"| {sB[2][0]} {sB[2][1]} {sB[2][2]} | {sB[2][3]} {sB[2][4]} {sB[2][5]} | {sB[2][6]} {sB[2][7]} {sB[2][8]} |")
    print(f"|-------+-------+-------|")
    print(f"| {sB[3][0]} {sB[3][1]} {sB[3][2]} | {sB[3][3]} {sB[3][4]} {sB[3][5]} | {sB[3][6]} {sB[3][7]} {sB[3][8]} |")
    print(f"| {sB[4][0]} {sB[4][1]} {sB[4][2]} | {sB[4][3]} {sB[4][4]} {sB[4][5]} | {sB[4][6]} {sB[4][7]} {sB[4][8]} |")
    print(f"| {sB[5][0]} {sB[5][1]} {sB[5][2]} | {sB[5][3]} {sB[5][4]} {sB[5][5]} | {sB[5][6]} {sB[5][7]} {sB[5][8]} |")
    print(f"|-------+-------+-------|")
    print(f"| {sB[6][0]} {sB[6][1]} {sB[6][2]} | {sB[6][3]} {sB[6][4]} {sB[6][5]} | {sB[6][6]} {sB[6][7]} {sB[6][8]} |")
    print(f"| {sB[7][0]} {sB[7][1]} {sB[7][2]} | {sB[7][3]} {sB[7][4]} {sB[7][5]} | {sB[7][6]} {sB[7][7]} {sB[7][8]} |")
    print(f"| {sB[8][0]} {sB[8][1]} {sB[8][2]} | {sB[8][3]} {sB[8][4]} {sB[8][5]} | {sB[8][6]} {sB[8][7]} {sB[8][8]} |")
    print(f"|-------+-------+-------|")

def input_Board():
    
    for r in range(0,9):
        for c in range(0,9):
            clear_term()
            sudokuBoard[r][c] = "_"
            printBoard(sudokuBoard)
            rc = input(f"put in the number at row {r+1} and column {c+1}: ")
            if rc == "":
                rc = 0
            rc = int(rc)
            sudokuBoard[r][c] = rc

    return(sudokuBoard)


        
sudokuBoardNotes = [
    [[],[],[],[],[],[],[],[],[]], #row 1
    [[],[],[],[],[],[],[],[],[]], #row 2
    [[],[],[],[],[],[],[],[],[]], #row 3
    [[],[],[],[],[],[],[],[],[]], #row 4
    [[],[],[],[],[],[],[],[],[]], #row 5
    [[],[],[],[],[],[],[],[],[]], #row 6
    [[],[],[],[],[],[],[],[],[]], #row 7
    [[],[],[],[],[],[],[],[],[]], #row 8
    [[],[],[],[],[],[],[],[],[]]  #row 9
]
#0,0 notes will be in [0][0][...]
#to access 0,0 sudokuBoard [0][0]

potentialNumbers = []

def lookAtRow(row, sudokuBoard):
    excludeNumbers = []
    for i in sudokuBoard[row]:
        if i != 0:
            excludeNumbers.append(i)
    return(excludeNumbers)

def lookAtColumn(column, sudokuBoard):
    excludeNumbers = []
    for i in range(0,9):
        j = sudokuBoard[i][column]
        if j != 0:
            excludeNumbers.append(j)
    return(excludeNumbers)

def lookAtGrid(row, column, sudokuBoard):
    excludeNumbers = []
    gridX = row//3
    gridY = column//3
    for x in range(0,3):
        for y in range(0,3):
            j = sudokuBoard[x+(gridX*3)][y+(gridY*3)]
            if j != 0:
                excludeNumbers.append(j)
    return(excludeNumbers)

def lookAtXY(row, column, sudokuBoard):

    potentialNumbers = [1,2,3,4,5,6,7,8,9]
    for n in lookAtRow(row,sudokuBoard):
        if n in potentialNumbers:
            potentialNumbers.remove(n)
    for n in lookAtColumn(column,sudokuBoard):
        if n in potentialNumbers:
            potentialNumbers.remove(n)
    for n in lookAtGrid(row, column,sudokuBoard):
        if n in potentialNumbers:
            potentialNumbers.remove(n)
    return(potentialNumbers)

def lookAtRowNotes(row, sudokuBoardNotes):
    excludeNumbers = []
    Numbers = []
    groups = []
    singles = []
    for i in sudokuBoardNotes[row]:
        for j in i:
            if(len(i) == 1):
                excludeNumbers.append(j)
            if(len(i)>1):
                groups.append([row,sudokuBoardNotes[row].index(i),j])
                if j not in Numbers:
                    Numbers.append(j)
                elif j not in excludeNumbers:
                    excludeNumbers.append(j)
    for i in groups:
        if i[2] not in excludeNumbers:
            singles.append(i)
    if(singles):
        return(singles)

def lookAtColumnNotes(column, sudokuBoardNotes):
    excludeNumbers = []
    Numbers = []
    groups = []
    singles = []
    for i in range(0,9):
        for j in sudokuBoardNotes[i][column]:
            if(len(sudokuBoardNotes[i][column]) == 1):
                excludeNumbers.append(j)
            if(len(sudokuBoardNotes[i][column])>1):
                groups.append([i,column,j])
                if j not in Numbers:
                    Numbers.append(j)
                elif j not in excludeNumbers:
                    excludeNumbers.append(j)
    for i in groups:
        if i[2] not in excludeNumbers:
            singles.append(i)
    if(singles):
        return(singles)

def lookAtGridNotes(row, column, sudokuBoardNotes):
    excludeNumbers = []
    Numbers = []
    groups = []
    singles = []
    gridX = row//3
    gridY = column//3
    for x in range(0,3):
        for y in range(0,3):
            for j in sudokuBoardNotes[x+(gridX*3)][y+(gridY*3)]:
                if(len(sudokuBoardNotes[x+(gridX*3)][y+(gridY*3)])==1):
                    excludeNumbers.append(j)
                if(len(sudokuBoardNotes[x+(gridX*3)][y+(gridY*3)])>1):
                    groups.append([x+(gridX*3),y+(gridY*3),j])
                    if j not in Numbers:
                        Numbers.append(j)
                    elif j not in excludeNumbers:
                        excludeNumbers.append(j)
    for i in groups:
        if i[2] not in excludeNumbers:
            singles.append(i)
    if(singles):
        return(singles)

def lookAtXYNotes(row, column, sudokuBoardNotes):
    rowSingles = lookAtRowNotes(row, sudokuBoardNotes)
    if(rowSingles is not None):
        for i in rowSingles:
            if i[0] == row and i[1] == column:
                return(i)
    columnSingles = lookAtColumnNotes(column, sudokuBoardNotes)
    if(columnSingles is not None):
        for i in columnSingles:
            if i[0] == row and i[1] == column:
                return(i)
    gridSingles = lookAtGridNotes(row, column,sudokuBoardNotes)
    if(gridSingles is not None):
        for i in gridSingles:
            if i[0] == row and i[1] == column:
                return(i)

def lookAtRowPairs(row, sudokuBoardNotes):
    notes = []
    pairs = []
    exclude = []
    for i in range(0,9):
        if((sudokuBoardNotes[row].count(sudokuBoardNotes[row][i]) == 2) and (len(sudokuBoardNotes[row][i])==2)):
            pairs.append([row,i,sudokuBoardNotes[row][i]])
            exclude.append(i)
    for i in range(0,9):
        if i not in exclude:
            for j in pairs:
                if j[2][0] in sudokuBoardNotes[row][i]:
                    sudokuBoardNotes[row][i].remove(j[2][0])
                if j[2][1] in sudokuBoardNotes[row][i]:
                    sudokuBoardNotes[row][i].remove(j[2][1])
    return(sudokuBoardNotes)

def lookAtColumnPairs(column, sudokuBoardNotes):
    notes = []
    pairs = []
    exclude = []
    for i in range(0,9):
        notes.append(sudokuBoardNotes[i][column])
    for i in range(0,9):
        if((notes.count(notes[i]) == 2) and (len(notes[i])==2)):
            pairs.append([i,column,notes[i]])
            exclude.append(i)
    for i in range(0,9):
        if i not in exclude:
            for j in pairs:
                if j[2][0] in sudokuBoardNotes[i][column]:
                    sudokuBoardNotes[i][column].remove(j[2][0])
                if j[2][1] in sudokuBoardNotes[i][column]:
                    sudokuBoardNotes[i][column].remove(j[2][1])
    return(sudokuBoardNotes)

def lookAtGridPairs(row, column, sudokuBoardNotes):
    notes = []
    pairs = []
    exclude = []
    gridX = row//3
    gridY = column//3
    for i in range(0,3):
        for j in range(0,3):
            notes.append(sudokuBoardNotes[gridX*3+i][gridY*3+j])
    for i in range(0,9):
        if((notes.count(notes[i]) == 2) and (len(notes[i])==2)):
            x = i//3
            y = i%3
            pairs.append([x+gridX*3,y+gridY*3,notes[i]])
            exclude.append(i)
    for i in range(0,9):
        if i not in exclude:
            x = i//3
            y = i%3
            for j in pairs:
                if j[2][0] in sudokuBoardNotes[x+gridX*3][y+gridY*3]:
                    sudokuBoardNotes[x+gridX*3][y+gridY*3].remove(j[2][0])
                if j[2][1] in sudokuBoardNotes[x+gridX*3][y+gridY*3]:
                    sudokuBoardNotes[x+gridX*3][y+gridY*3].remove(j[2][1])
    return(sudokuBoardNotes)

def loopBoardNotes(sudokuBoard, sudokuBoardNotes):
    singles = []
    for r in range(0,9):
        for c in range(0,9):
            if sudokuBoard[r][c] == 0:
                sudokuBoardNotes[r][c] = lookAtXY(r,c,sudokuBoard)
            else:
                sudokuBoardNotes[r][c] = [sudokuBoard[r][c]]
    return(sudokuBoardNotes)

def loopBoard(sudokuBoard, sudokuBoardNotes):
    n=0
    while(n <99):
        thenNotes = sudokuBoardNotes
        thenBoard = sudokuBoard
        done = True
        sudokuBoardNotes = loopBoardNotes(sudokuBoard, sudokuBoardNotes)
        if n>2:
            for r in range(0,9):
                for c in range(0,9):
                    sudokuBoardNotes = lookAtRowPairs(c, sudokuBoardNotes)
                    sudokuBoardNotes = lookAtColumnPairs(c, sudokuBoardNotes)
                    sudokuBoardNotes = lookAtGridPairs(r,c, sudokuBoardNotes)
                    single = lookAtXYNotes(r,c, sudokuBoardNotes)
                    if (single is not None):
                        sudokuBoardNotes[r][c] = [single[2]]
        for r in range(0,9):
            for c in range(0,9):
                if(len(sudokuBoardNotes[r][c]) == 0):
                    sudokuBoardNotes[r][c] == lookAtXYNotes(r, c, sudokuBoardNotes)
                if len(sudokuBoardNotes[r][c]) == 1:
                    sudokuBoard[r][c] = sudokuBoardNotes[r][c][0]
                if sudokuBoard[r][c] == 0:
                    done = False      
        if(n==97 ):
            testBoard = [row[:] for row in sudokuBoard]
            for r in range(0,9):
                for c in range(0,9):
                    testBoard[r][c] = sudokuBoard[r][c]
            sudokuBoard = bruteBoard(sudokuBoard, sudokuBoardNotes,0,0,testBoard)
            return(sudokuBoard)
            done = True
        if(done):
            print(n)
            n=999
        n +=1
    return(sudokuBoard)
    

        
def bruteBoard(sudokuB, sudokuBN,r,c, testB):
    old = testB[r][c]
    for i in sudokuBN[r][c]:
        #print(r,c,i)    
        testB[r][c] = i
        if check_board(testB):
            if(c ==8 and r ==8):
                return(testB)
            nextR = r
            nextC = c
            if nextC == 8:
                nextC = -1
                nextR += 1
            if bruteBoard(sudokuB, sudokuBN,nextR,nextC+1, testB):
                return(testB)
        testB[r][c] = old
    return(False)

def check_board(sudokuBoard):
    checkingNums=[]
    ## row checking
    for r in sudokuBoard:
        for num in range(0,9):
            if r[num]!=0:
                for c in checkingNums:
                    if c == r[num]:
                        return False
                checkingNums.append(r[num])
        checkingNums = []
    checkingNums = []
    for c in range(0,9):
        for i in range(0,9):
            j = sudokuBoard[i][c]
            if j!= 0:
                for cj in checkingNums:
                    if cj == j:
                        return False
                checkingNums.append(j)
        checkingNums = []
    checkingNums = []
    ## grid checking
    for i in range(0,3):
        for a in range(0,3):
            for x in range(0,3):
                for y in range(0,3):
                    j = sudokuBoard[x+(i*3)][y+(a*3)]
                    if j!= 0:
                        for cj in checkingNums:
                            if cj == j:
                                return False
                        checkingNums.append(j)
            checkingNums = []
    checkingNums = []
    return(True)
    


def main():
    continueBool = False
    while(not continueBool):
        clear_term()
        print("1: Custom Board\n2:Demo Board Easy\n3:Demo Board Hard\n4:Demo Board Extreme")
        selectBoard = input("Select an option: ")
        if(selectBoard=="1"):
            sudokuBoard = input_Board()
            continueBool=True
        elif(selectBoard=="2"):
            sudokuBoard = boards(selectBoard)
            continueBool=True
        elif(selectBoard=="3"):
            sudokuBoard = boards(selectBoard)
            continueBool=True
        elif(selectBoard=="4"):
            sudokuBoard = boards(selectBoard)
            continueBool=True
        else:
            input("Please pick one of the options above, press enter to try again.")
    clear_term()
    printBoard(sudokuBoard)
    input("Press enter to solve the board above.")
    sudokuBoardSolved = loopBoard(sudokuBoard, sudokuBoardNotes)

    input("Press enter to print the solved board: ")
    clear_term()
    printBoard(sudokuBoardSolved)
    if input("Would you like to try again? y/n: ") == "y":
        main()
    return()


main()