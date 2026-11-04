from random import choice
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


def carve_perfect(entry: tuple[int, int], maze_matrix: list[list[int]],
                  visited_matrix: list[list[bool]]) -> None:

    step_list: list[tuple[int,int]] = [entry]

    while len(step_list) > 0:

        cell_c, cell_r = step_list[-1]
        visited_matrix[cell_r][cell_c] = True

        possible_d: list[int] = Compass.find_possible_direction(cell_r, cell_c, maze_matrix, visited_matrix)
        if len(possible_d) > 0:
            next_d: int = choice(possible_d)

            maze_matrix[cell_r][cell_c] &= ~next_d

            cell_r += Compass._move_dir_dict[next_d][0]
            cell_c += Compass._move_dir_dict[next_d][1]

            maze_matrix[cell_r][cell_c] &= ~Compass._oposite_dir_dict[next_d]

            step_list.append((cell_c, cell_r))

        else:
            step_list.pop()


def carve_pacman(configs: Config, maze_matrix: list[list[int]],
                  visited_matrix: list[list[bool]]) -> None:


# ◦ every corridor is reachable (full connectivity), so the whole board can be filled
#     with pac-gums and remains winnable;
# ◦ the four corners and the centre are open corridors (the ghosts and super-pacgums sit in the corners, the player starts in the centre);
# ◦ it offers at least two independent routes (loops), so that a chased player
#     always has an alternative (a perfect maze, or a perfect maze with merely one
#     wall removed (a single loop), is therefore not acceptable in this mode);
# ◦ dead-ends should stay rare (a couple are tolerated); a board with no dead-end
#     at all is the ideal and is rewarded as a bonus (see the Bonuses chapter).
    
    print("No packman maze here just yet!!\n")