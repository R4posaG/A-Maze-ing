

def display_maze(matrix):
    height = len(matrix)
    width = len(matrix[0]) if height > 0 else 0

    maze = [[0 for _ in range(width * 2)] for _ in range(height * 2)]
    r = 0
    while r  < height*2:
        c = 0
        while c < width*2:
            if r != 0 and c != 0:
                maze[r][c] = matrix[r // 2][c // 2]
            elif r == 0:
                maze[r][c] = matrix[r][c // 2]
            elif c == 0:
                maze[r][c] = matrix[r // 2][c]
            else:
                maze[r][c] = matrix[r][c]
            c += 2
        r += 2

    for r in range(height*2):
        print("", end="")
        for c in range(width*2):
            if maze[r][c] == 0 and (((c + 1 < width * 2) and (maze[r][c + 1] == 7)) or ((r + 1 < height * 2) and (maze[r + 1][c] == 14))):
                print("  ", end="")
            elif maze[r][c] == 0:
                print("==", end="")
            else:
                print("  ", end="")
        print("")
    print()

    """"
    VERDE = "\033[92m"
    RESET = "\033[0m"

    for r in matrix[1:]:
        print("[ ", end="")
        
        for cell in r:
            hex_char = f"{cell:x}".upper()
            
            # Imprime com cor
            if hex_char != "F":
                print(f"{VERDE}{hex_char}{RESET} ", end="")
            else:
                print(f"{hex_char} ", end="")
                
        print("]")
    print()
    """