import sys
import src
import numpy
# import pygame
import random


class Maze():
    north = 1
    east = 2
    south = 4
    west = 8



def gen_direction() -> str:
    return random.choice(["N", "L", "S", "W"])

def main() -> None:

    path_list: list[tuple[int,int]] = []

    config_dict = src.read_config_file(sys.argv[1])

    matrix = numpy.random.randint(15, 16, size=(config_dict["HEIGHT"], config_dict["WIDTH"]))
    entry_r, entry_c = [int(n) for n in config_dict["ENTRY"].split(",")]
    exit_r, exit_c = [int(n) for n in config_dict["EXIT"].split(",")]

    path_list.append((entry_r, entry_c))

    for r in matrix:
        print(r)
    print()

    while entry_r+1 < config_dict["HEIGHT"]:
        next_cell = gen_direction()
        while ((entry_r == 0 and next_cell == "N")
            or (entry_r == config_dict["HEIGHT"] - 1 and next_cell == "S")
            or (entry_c == 0 and next_cell == "W" )
            or (entry_c == config_dict["WIDTH"] - 1 and next_cell == "L")):
            next_cell = gen_direction()

        if next_cell == "N":
            matrix[entry_r][entry_c] &= ~Maze.north
            entry_r -= 1
            matrix[entry_r][entry_c] &= ~Maze.south

        elif next_cell == "L":
            matrix[entry_r][entry_c] &= ~Maze.east
            entry_c += 1
            matrix[entry_r][entry_c] &= ~Maze.west

        elif next_cell == "S":
            matrix[entry_r][entry_c] &= ~Maze.south
            entry_r += 1
            matrix[entry_r][entry_c] &= ~Maze.north

        else: #next_cell == "W"
            matrix[entry_r][entry_c] &= ~Maze.west
            entry_c -= 1
            matrix[entry_r][entry_c] &= ~Maze.east
    
        path_list.append((entry_r, entry_c))

    print(path_list)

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

    
