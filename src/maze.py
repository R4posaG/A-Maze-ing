from random import randint, choice
from src import Config, Compass


def carve_42(visited_matrix: list[list[bool]]) -> list[tuple[int, int]]:

    center_row = len(visited_matrix) // 2
    center_col = len(visited_matrix[0]) // 2

    coord_42_list : list[tuple[int, int]] = []

    """4"""
    coord_42_list.append((center_row - 2, center_col - 3))
    coord_42_list.append((center_row - 1, center_col - 3))

    coord_42_list.append((center_row, center_col - 3))
    coord_42_list.append((center_row, center_col - 2))
    coord_42_list.append((center_row, center_col - 1))

    coord_42_list.append((center_row + 1, center_col - 1))
    coord_42_list.append((center_row + 2, center_col - 1))

    """2"""
    coord_42_list.append((center_row - 2, center_col + 1))
    coord_42_list.append((center_row - 2, center_col + 2))
    coord_42_list.append((center_row - 2, center_col + 3))

    coord_42_list.append((center_row - 1, center_col + 3))

    coord_42_list.append((center_row, center_col + 1))
    coord_42_list.append((center_row, center_col + 2))
    coord_42_list.append((center_row, center_col + 3))

    coord_42_list.append((center_row + 1, center_col + 1))

    coord_42_list.append((center_row + 2, center_col + 1))
    coord_42_list.append((center_row + 2, center_col + 2))
    coord_42_list.append((center_row + 2, center_col + 3))

    for c, r in coord_42_list:
        visited_matrix[c][r] = True

    return coord_42_list


def carve_perfect(maze_matrix: list[list[int]],
                  visited_matrix: list[list[bool]],
                  logo_list: list[tuple[int, int]]) -> None:

    row: int = randint(0, len(maze_matrix) - 1)
    col: int = randint(0, len(maze_matrix[0]) - 1)
    step_list: list[tuple[int,int]] = [(col, row)]

    while len(step_list) > 0:

        col, row = step_list[-1]
        visited_matrix[row][col] = True

        possible_d: list[int] = Compass.find_possible_direction(row, col, maze_matrix, visited_matrix)
        if len(possible_d) > 0:
            next_d: int = choice(possible_d)

            maze_matrix[row][col] &= ~next_d

            row += Compass._move_dir_dict[next_d][0]
            col += Compass._move_dir_dict[next_d][1]

            maze_matrix[row][col] &= ~Compass._oposite_dir_dict[next_d]

            step_list.append((col, row))

        else:
            step_list.pop()

"""gotta fix the 42 logo boundaries"""
def carve_pacman(maze_matrix: list[list[int]],
                 visited_matrix: list[list[bool]],
                 logo_list: list[tuple[int, int]]) -> None:

    carve_perfect(maze_matrix, visited_matrix, logo_list)

    maze_height = len(maze_matrix) - 1
    maze_width = len(maze_matrix[0]) - 1

    _fixed: list[tuple[int,int]] = [(0,0), (0,maze_width), (maze_height,0), (maze_height,maze_width)]
    for row, col in _fixed:
        visited_matrix[row][col] = True

        if col == 0:
            maze_matrix[row][col] &= ~Compass._E
        if col == maze_width:
            maze_matrix[row][col] &= ~Compass._W
        if row == maze_height:
            maze_matrix[row][col] &= ~Compass._N
        if row == 0:
            maze_matrix[row][col] &= ~Compass._S

    for row in range(maze_height + 1):
        for col in range(maze_width + 1):
            closed: list[int] = []

            if (row,col) in logo_list:
                continue

            for d in [Compass._N, Compass._E, Compass._S, Compass._W]:
                if maze_matrix[row][col] & d:
                    closed.append(d)

            if len(closed) == 3:
                if row == 0 and Compass._N in closed:
                    closed.remove(Compass._N)
                if col == maze_width and Compass._E in closed:
                    closed.remove(Compass._E)
                if row == maze_height and Compass._S in closed:
                    closed.remove(Compass._S)
                if col == 0 and Compass._W in closed:
                    closed.remove(Compass._W)

                # print(f"{row,col}: closed {closed} -> {new_d}")
                while len(closed) >= 1:
                    new_d: int = choice(closed)

                    next_row = row + Compass._move_dir_dict[new_d][0]
                    next_col = col + Compass._move_dir_dict[new_d][1]

                    if maze_matrix[next_row][next_col] not in logo_list:
                        maze_matrix[row][col] &= ~new_d
                        maze_matrix[next_row][next_col] &= ~Compass._oposite_dir_dict[new_d]
                        break

                    closed.remove(new_d)
