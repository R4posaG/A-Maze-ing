from .compass import Compass


def find_path(entry: tuple[int, int],
              exit: tuple[int, int],
              maze_matrix: list[list[int]]) -> list[tuple[int, int]]:
    """Finds the shortest path from entry to exit using breadth-first search.

    Args:
        entry: Starting (x, y) coordinates in the maze.
        exit: Target (x, y) coordinates in the maze.
        maze_matrix: 2D grid of bitmask integers representing cell walls.

    Returns:
        An ordered list of (x, y) coordinates from entry to exit.
    """
    width: int = len(maze_matrix[0])
    height: int = len(maze_matrix)

    visited_matrix = [
        [False for _ in range(width)] for _ in range(height)]

    move_dict: dict[tuple[int, int], tuple[int, int]] = {}
    explore_list: list[tuple[int, int]] = [entry]
    path_list: list[tuple[int, int]] = []

    while len(explore_list) > 0:

        col, row = explore_list.pop(0)
        visited_matrix[row][col] = True

        direction_list = Compass.find_possible_direction(row, col,
                                                         maze_matrix,
                                                         visited_matrix)

        for d in direction_list:

            if maze_matrix[row][col] & d:
                continue

            next_row = row + Compass._move_dir_dict[d][0]
            next_col = col + Compass._move_dir_dict[d][1]

            if not visited_matrix[next_row][next_col]:
                visited_matrix[next_row][next_col] = True
                move_dict[(next_row, next_col)] = (row, col)
                explore_list.append((next_col, next_row))

        if (next_col, next_row) == exit:
            break

    col, row = exit
    while True:
        path_list.append((col, row))
        if (col, row) == entry:
            break
        row, col = move_dict[(row, col)]

    path_list.reverse()

    return path_list
