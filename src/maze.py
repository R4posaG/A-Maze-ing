from src import Compass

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
                  visited_matrix: list[list[bool]]) -> None:

    path_list: list[tuple[int,int]] = [(0,0)]

    matrix_height = len(maze_matrix)
    matrix_width = len(maze_matrix[0])

    carve_42(visited_matrix)

    while len(path_list) > 0:

        (cell_c, cell_r) = path_list[-1]

        visited_matrix[cell_r][cell_c] = True
        possible_d: list[int] = [Compass._N, Compass._E, Compass._S, Compass._W]
        next_d: int

        if cell_r == 0 or visited_matrix[cell_r - 1][cell_c]:
            possible_d.remove(Compass._N)
        if cell_r == matrix_height - 1 or visited_matrix[cell_r + 1][cell_c]:
            possible_d.remove(Compass._S)
        if cell_c == 0 or visited_matrix[cell_r][cell_c - 1]:
            possible_d.remove(Compass._W)
        if cell_c == matrix_width - 1 or visited_matrix[cell_r][cell_c + 1]:
            possible_d.remove(Compass._E)


        if len(possible_d) > 0:
            next_d = Compass.next_direction(None, possible_d)

            maze_matrix[cell_r][cell_c] &= ~next_d

            cell_r += Compass._move_dir_dict[next_d][0]
            cell_c += Compass._move_dir_dict[next_d][1]

            maze_matrix[cell_r][cell_c] &= ~Compass._oposite_dir_dict[next_d]

            path_list.append((cell_c, cell_r))

        else:
            path_list.pop()

    # print(path_list, end="\n\n")

def carve_pacman(maze_matrix: list[list[int]],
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