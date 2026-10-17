import sys
import src
import numpy
import pygame
import random


class Maze():
    north = 1
    east = 2
    south = 4
    west = 8


def main() -> None:

    path_list: list[tuple[int,int]] = []

    config_dict = src.read_config_file(sys.argv[1])

    np_matrix = numpy.random.randint(15, 16, size=(config_dict["HEIGHT"], config_dict["WIDTH"]))
    e_x, e_y = [int(n) for n in config_dict["ENTRY"].split(",")]

    path_list.append((e_x, e_y))

    pygame.init()
    screen = pygame.display.set_mode((720, 480))
    clock = pygame.time.Clock()
    running = True

    pygame.display.set_caption("A-maze-ing")

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        screen.fill("darkgreen")
        rect = pygame.Rect(0,0,30,30)

        pygame.draw.rect(screen, "black", rect=rect, width=2)
        pygame.Rect.move_ip(rect, 30, 0)
        
        pygame.draw.rect(screen, "gray", rect=rect, width=2)
        pygame.Rect.move_ip(rect, 0, 30)

        pygame.draw.rect(screen, "red", rect=rect, width=2)
        


        pygame.display.flip()

        clock.tick(60)

    pygame.quit()

    # for r in np_matrix:
    #     print(r)
    # print()

# def create_path(entry: tuple[int,int])
#             # print(f"{r},{c} = {np_matrix[r][c]}")
#             if gen_direction() == "N" and r == 0:
                


# def gen_direction() -> str:
#     return random.choice(["N", "L", "S", "W"])

if __name__ == "__main__":
    main()

    
