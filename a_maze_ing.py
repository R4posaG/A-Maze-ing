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


def next_direction(directions: list[Compass]) -> Compass:
    return random.choice(directions)
    
def gen_path(configs: Config) -> None:

    move_dict: dict[Compass, tuple[int, int]] = {
        Compass.N:(-1, 0), 
        Compass.E:(0, 1), 
        Compass.S:(1, 0), 
        Compass.W:(0, -1)}

    oposite_dict: dict[Compass, Compass] = {
        Compass.N: Compass.S,
        Compass.S: Compass.N,
        Compass.E: Compass.W,
        Compass.W: Compass.E
    }

    path_list: list[tuple[int,int]] = []
    path_list.append(configs.entry)

    maze_matrix = numpy.full((configs.height, configs.width), 15, int)
    visited_matrix = numpy.full((configs.height, configs.width), False, bool)

    # center_r = configs.height // 2
    # center_c = configs.width // 2
    # print(center_r, center_c)

    while path_list[-1] != (configs.exit[1], configs.exit[0]):

        (cell_r, cell_c) = path_list[-1]

        visited_matrix[cell_r][cell_c] = True
        possible_d: list[Compass] = [Compass.N, Compass.E, Compass.S, Compass.W]
        next_d: Compass

        if cell_r == 0 or visited_matrix[cell_r - 1][cell_c]:
            possible_d.remove(Compass.N)
        if cell_r == configs.height - 1 or visited_matrix[cell_r + 1][cell_c]:
            possible_d.remove(Compass.S)
        if cell_c == 0 or visited_matrix[cell_r][cell_c - 1]:
            possible_d.remove(Compass.W)
        if cell_c == configs.width - 1 or visited_matrix[cell_r][cell_c + 1]:
            possible_d.remove(Compass.E)


        if len(possible_d) > 0:
            next_d = next_direction(possible_d)
            # print(f"{path_list[-1]} -> {next_d.name} from {[d.name for d in possible_d]}")

            maze_matrix[cell_r][cell_c] &= ~next_d.value

            cell_r += move_dict[next_d][0]
            cell_c += move_dict[next_d][1]

            maze_matrix[cell_r][cell_c] &= ~oposite_dict[next_d].value

            path_list.append((cell_r, cell_c))


        else:
            if len(path_list) == 1:
                break
            path_list.pop()

    print(path_list, end="\n\n")

    draw_maze(maze_matrix)

############################ test ####################


def main() -> None:
    print("\n\n=== A-Maze-ing ===\n\n")

    try:
        configs = Config.read_config_file("config.txt")
        gen_path(configs)
    
    except ValueError as e:
        print(f"Caught ValueError: {e}")



if __name__ == "__main__":
    main()
