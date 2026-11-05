from src import Config, Compass


def find_path(configs: Config, maze_matrix: list[list[int]]) -> list[tuple[int,int]]:
    
    visited_matrix = [[False for c in range(configs.width)] for r in range(configs.height)]
    move_dict: dict[tuple[int,int], tuple[int,int]] = {}
    explore_list: list[tuple[int, int]] = []
    path_list: list[tuple[int, int]] = []

    explore_list.append((configs.entry[1], configs.entry[0]))

    while len(explore_list) > 0:

        row, col = explore_list.pop(0)
        visited_matrix[row][col] = True

        direction_list = Compass.find_possible_direction(row,col, maze_matrix, visited_matrix)

        for d in direction_list:

            if maze_matrix[row][col] & d:
                continue

            next_row = row + Compass._move_dir_dict[d][0]
            next_col = col + Compass._move_dir_dict[d][1]

            if not visited_matrix[next_row][next_col]:
                visited_matrix[next_row][next_col] = True
                move_dict[(next_row,next_col)] = (row,col)
                explore_list.append((next_row, next_col))

    # print(move_dict)

    col, row = configs.exit
    while (col,row) != configs.entry:
        path_list.append((col,row))
        row, col = move_dict[(row,col)]

    path_list.append(configs.entry)
    path_list.reverse()
    
    # print(path_list)

    return path_list