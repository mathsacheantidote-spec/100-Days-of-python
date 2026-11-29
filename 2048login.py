"""2048 Game in Python
Last Updated :
5 Aug, 2026
2048 is a single-player puzzle game in which tiles with the same value are combined to create a tile with the value 2048. The game can be implemented in Python using a 4×4 matrix, with all game operations performed through the console without requiring a graphical user interface (GUI).

The project consists of two Python files:

logic.py – Implements the game logic, including tile movement, merging, random tile generation, and game state checks.
2048.py – Initializes the game, accepts user input, and displays the updated game board."""
import random
def start_game():
    mat = []
    for i in  range(4):
        mat.append([0] * 4)

    print("Commands are as follow : \n")
    print("W or w : Move Up\n")
    print("A or a : Move Left\n")
    print("D or d : Move right\n")
    print("S or s : Move down")

    add_new_2(mat)
    return mat

def findEmpty(mat):
    for i in range(4):
        for j in range(4):
            if mat[i][j] == 0 :
                return i , j
    return None, None


def add_new_2(mat):
    if all(all(cell != 0 for cell in row ) for row in mat):
        return
    tries = 0 
    while tries < 15:
        r  = random.randint(0,3)
        c  = random.randint(0,3)
        if mat[r][c] == 0:
            mat[r][c] = 2
            return
        tries += 1

        r,c = findEmpty(mat)

        if r is not None and c is not None:
            mat[r][c] =2

def current_state(mat):
    for i in range (4):
        for j in range(4):
            if(mat[i][j] == 4):
                return "Won!"
            
    for i in range (4):
        for j in range(4):
            if(mat[i][j] == 0):
                return "Game Not over."

    return "Lost"

def compress(mat):
    changed = False
    new_mat = []
    for i in range(4):
        new_mat.append([0]*4)

    for i in range(4):
        pos =0
        for j in range(4):
            if(mat[i][j] != 0):
                new_mat[i][pos] = mat[i][j]
            if(j != pos):
                changed = True
            pos += 1
    return new_mat , changed

def merge(mat):
    for i  in range(4):
        changed = False
        for j in range(3):
            if(mat[i][j] != 0 and mat[i][j] == mat[i][j+1] ):
                mat[i][j] = 2 * mat[i][j]
                mat[i][j+1] = 0
                changed = True

    return mat , changed


def reverse(mat):
    new_mat = []
    for i in range(4):
        new_mat.append([])
        for j in range(4):
            new_mat.append([i][3-j])

    return new_mat

def transpose(mat):
    new_mat = []
    for i in range(4):
        new_mat.append([])
        for j in range(4):
            new_mat[i][j] = mat[i][3-j]
    return new_mat