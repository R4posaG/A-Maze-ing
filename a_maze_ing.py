import sys
import src
import random

try:
    import numpy
    import pygame
except ImportError as ie:
    print(f"A-maze-ing Error: {ie}.")
    sys.exit(1)

class Maze():
    north = 1
    east = 2
    south = 4
    west = 8

def gen_direction() -> str:
    return random.choice(["N", "L", "S", "W"])

def main() -> None:

    # if len(sys.argv) != 2 or sys.argv[1] != "config.txt":
    #     print("A-maze-ing error: Missing 'config.txt' file.\n")
    #     sys.exit(1)

    config_dict = src.read_config_file(sys.argv[1])

    path_list: list[tuple[int,int]] = []

    matrix = numpy.random.randint(15, 16, size=(config_dict["HEIGHT"], config_dict["WIDTH"]))
    entry_c, entry_r = [int(n) for n in config_dict["ENTRY"].split(",")]
    exit_c, exit_r = [int(n) for n in config_dict["EXIT"].split(",")]

    path_list.append((entry_r, entry_c))

    for r in matrix:
        print(r)
    print()

    while entry_r+1 != exit_r and entry_c+1 != exit_c:
        next_cell = gen_direction()
        while ((entry_r == 0 and next_cell == "N")
            or (entry_r == config_dict["HEIGHT"] - 1 and next_cell == "S")
            or (entry_c == 0 and next_cell == "W" )
            or (entry_c == config_dict["WIDTH"] - 1 and next_cell == "L")):
            next_cell = gen_direction()

        if next_cell == "N":
            if tuple((entry_r -1, entry_c)) not in path_list:
                matrix[entry_r][entry_c] &= ~Maze.north
                entry_r -= 1
                matrix[entry_r][entry_c] &= ~Maze.south
                path_list.append((entry_r, entry_c))

        elif next_cell == "L":
            if tuple((entry_r, entry_c + 1)) not in path_list:
                matrix[entry_r][entry_c] &= ~Maze.east
                entry_c += 1
                matrix[entry_r][entry_c] &= ~Maze.west
                path_list.append((entry_r, entry_c))

        elif next_cell == "S":
            if tuple((entry_r + 1, entry_c)) not in path_list:
                matrix[entry_r][entry_c] &= ~Maze.south
                entry_r += 1
                matrix[entry_r][entry_c] &= ~Maze.north
                path_list.append((entry_r, entry_c))

        else: #next_cell == "W"
            if tuple((entry_r, entry_c -1)) not in path_list:
                matrix[entry_r][entry_c] &= ~Maze.west
                entry_c -= 1
                matrix[entry_r][entry_c] &= ~Maze.east
                path_list.append((entry_r, entry_c))



    print(path_list, end="\n\n")

    for r in matrix:
        print(r)
    print()

    # pygame.init()
    # screen = pygame.display.set_mode((720, 480))
    # clock = pygame.time.Clock()
    # running = True

    # pygame.display.set_caption("A-maze-ing")

    # while running:
    #     for event in pygame.event.get():
    #         if event.type == pygame.QUIT:
    #             running = False

    #     screen.fill("darkgreen")
    #     rect = pygame.Rect(0,0,30,30)

    #     pygame.draw.rect(screen, "black", rect=rect, width=2)
    #     pygame.Rect.move_ip(rect, 30, 0)
        
    #     pygame.draw.rect(screen, "gray", rect=rect, width=2)
    #     pygame.Rect.move_ip(rect, 0, 30)

    #     pygame.draw.rect(screen, "red", rect=rect, width=2)
        


    #     pygame.display.flip()

    #     clock.tick(60)

    # pygame.quit()



if __name__ == "__main__":
    main()

    
