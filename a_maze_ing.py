from src import Config, draw_maze
import numpy
import random
import enum
import time


class Maze():
    NORTH = 1   # 0001
    EAST = 2    # 0010
    SOUTH = 4   # 0100
    WEST = 8    # 1000

    OPOSITE = {NORTH:SOUTH, EAST:WEST, SOUTH:NORTH, WEST:EAST}

    MOVE = {NORTH:(-1, 0), EAST:(0, 1), SOUTH:(1, 0), WEST:(0, -1)}


def gen_direction() -> str:
    return random.choice(["N", "E", "S", "W"])


def move_a_cell(r, c, visited, matrix, direction):
    dr, dc = Maze.MOVE[direction]
    next_r = r + dr
    next_c = c + dc

    # comentei temporariamente porque estava a dar algum problema
    # if (next_r, next_c) not in visited:
    matrix[r][c] &= ~direction
    r = next_r
    c = next_c
    matrix[r][c] &= ~Maze.OPOSITE[direction]
    if (r, c) not in visited:
        visited.append((r, c))

    return r, c

############################ test ####################



class Compass(enum.Enum):
    N = 1 #0001
    E = 2 #0010
    S = 4 #0100
    W = 8 #1000

    def next_direction(directions: list[int]) -> int:
        return random.choice(directions)
    
def gen_path(configs: Config) -> None:

    path_list: list[tuple[int|int]] = []
    path_list.append(configs.entry)

    exit_r, exit_c = configs.exit

    matrix = numpy.random.randint(15, 16, size=(configs.height, configs.width))

    for r in matrix:
        print(r)
    print()

    cell_r, cell_c = configs.entry
    stuck_flag: int = 0
    while (cell_r, cell_c) != configs.exit:
        possible_d: list[Compass] = []
        next_d: Compass

        if cell_r == 0:
            possible_d.append(Compass.S)
        elif cell_r == configs.height - 1:
            possible_d.append(Compass.N)
        else:
            possible_d.extend([Compass.N, Compass.S])

        if cell_c == 0:
            possible_d.append(Compass.E)
        elif cell_c == configs.width - 1:
            possible_d.append(Compass.W)
        else:
            possible_d.extend([Compass.E, Compass.W])

        if len(path_list) >= 2 :
            if next_d == Compass.N and Compass.S in possible_d:
                possible_d.remove(Compass.S)
            elif next_d == Compass.S and Compass.N in possible_d:
                possible_d.remove(Compass.N)
            elif next_d == Compass.E and Compass.W in possible_d:
                possible_d.remove(Compass.W)
            elif next_d == Compass.W and Compass.E in possible_d:
                possible_d.remove(Compass.E)
            else:
                pass

        next_d = Compass.next_direction(possible_d)
        print(f"({cell_r},{cell_c}) -> {next_d.name} from {[d.name for d in possible_d]}")

        if next_d == Compass.N and ((cell_r - 1, cell_c) not in path_list):
            matrix[cell_r][cell_c] &= ~Compass.N.value
            cell_r -= 1
            matrix[cell_r][cell_c] &= ~Compass.S.value

        elif next_d == Compass.S and ((cell_r + 1, cell_c) not in path_list):
            matrix[cell_r][cell_c] &= ~Compass.S.value
            cell_r += 1
            matrix[cell_r][cell_c] &= ~Compass.N.value
        elif next_d == Compass.E and ((cell_r, cell_c + 1) not in path_list):
            matrix[cell_r][cell_c] &= ~Compass.E.value
            cell_c += 1
            matrix[cell_r][cell_c] &= ~Compass.W.value
        elif next_d == Compass.W and ((cell_r, cell_c - 1) not in path_list):
            matrix[cell_r][cell_c] &= ~Compass.W.value
            cell_c -= 1
            matrix[cell_r][cell_c] &= ~Compass.E.value
        else:
            stuck_flag += 1
            print(f"stuck = {stuck_flag}")
            if stuck_flag == 5:
                path_list.pop()
                cell_r, cell_c = path_list[-1]
                print(cell_r, cell_c)
                stuck_flag = 0
            continue

        path_list.append((cell_r, cell_c))
        
        if len(path_list) == 10:
            break
        time.sleep(0.3)

    print()
    print(path_list)
    for r in matrix:
        print(r)

############################ test ####################

def generate_maze(configs: Config) -> None:

    path_list: list[tuple[int,int]] = []

    matrix = numpy.random.randint(15, 16, size=(configs.height, configs.width))
    
    # draw_maze(configs.height, configs.width)
    gen_path(configs)
    
    entry_c, entry_r = configs.entry
    exit_c, exit_r = configs.exit

    # path_list.append((entry_r, entry_c))

    # # for r in matrix:
    # #     print(r)
    # # print()

    # directions = {"N": Maze.NORTH, "E": Maze.EAST, "S": Maze.SOUTH, "W": Maze.WEST}

    # while (entry_r, entry_c) != (exit_r, exit_c):
    #     next_cell = gen_direction()

    #     while ((entry_r == 0 and next_cell == "N")
    #         or (entry_r == configs.height - 1 and next_cell == "S")
    #         or (entry_c == 0 and next_cell == "W" )
    #         or (entry_c == configs.width - 1 and next_cell == "E")):
    #         next_cell = gen_direction()

    #     direction = directions[next_cell]
    #     entry_r, entry_c = move_a_cell(entry_r, entry_c, path_list, matrix, direction)

    # print(path_list, end="\n\n")

    # for r in matrix:
    #     # com os numeros decimais as linhas com numeros acima de 10 ficavam 
    #     # maiores que as linhas so com numeros abaixo de 9
    #     hex_row = "[" + " ".join(f"{cell:x}" for cell in r) + "]"
    #     print(hex_row)
    # print()


def main() -> None:
    print("\n\n=== A-Maze-ing ===\n\n")

    try:
        configs = Config.read_config_file("config.txt")
        generate_maze(configs)
    
    except ValueError as e:
        print(f"Caught ValueError: {e}")



if __name__ == "__main__":
    main()
