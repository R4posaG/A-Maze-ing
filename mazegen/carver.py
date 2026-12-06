import random
from .compass import Compass


def carve_42(visited_matrix: list[list[bool]]
             ) -> list[tuple[int, int]]:
    """Marks the central 42 logo cells as visited and returns their coords.

    Args:
        perfect: Whether the maze is perfect (no loops/dead-end removal).
        visited_matrix: 2D grid tracking visited maze cells.

    Returns:
        A list of (row, col) coordinates forming the 42 logo.
    """
    center_row = len(visited_matrix) // 2
    center_col = len(visited_matrix[0]) // 2

    pattern_42: list[tuple[int, int]] = [
        # 4
        (-2, -3), (-1, -3), (0, -3), (0, -2), (0, -1), (1, -1), (2, -1),
        # 2
        (-2, 1), (-2, 2), (-2, 3), (-1, 3), (0, 1), (0, 2), (0, 3), (1, 1),
        (2, 1), (2, 2), (2, 3)
    ]

    coord_42_list: list[tuple[int, int]] = []
    for r, c in pattern_42:
        coord_42_list.append((center_row + r, center_col + c))
        visited_matrix[center_row + r][center_col + c] = True

    return coord_42_list


def carve_perfect_dfs(seed: int | None,
                      maze_matrix: list[list[int]],
                      visited_matrix: list[list[bool]]) -> None:
    """Carves a perfect maze using randomized depth-first search.

    Args:
        seed: Optional random seed for reproducible generation.
        maze_matrix: 2D grid representing maze cell wall bitmasks.
        visited_matrix: 2D grid tracking visited maze cells.
    """
    if seed is not None:
        random.seed(seed)

    visited_matrix[0][0] = True
    step_list: list[tuple[int, int]] = [(0, 0)]
    while step_list:
        row, col = Compass.move_cell(*step_list[-1], maze_matrix,
                                     visited_matrix)
        if row is None or col is None:
            step_list.pop()
        else:
            step_list.append((row, col))
            visited_matrix[row][col] = True


def carve_perfect_prims(seed: int | None,
                        maze_matrix: list[list[int]],
                        visited_matrix: list[list[bool]]) -> None:
    """Carves a perfect maze using Prim's algorithm.

    Args:
        seed: Optional random seed for reproducible generation.
        maze_matrix: 2D grid representing maze cell wall bitmasks.
        visited_matrix: 2D grid tracking visited maze cells.
    """
    if seed is not None:
        random.seed(seed)

    visited_matrix[0][0] = True
    explorer_lst: list[tuple[int, int]] = [(0, 0)]
    while explorer_lst:
        row, col = random.choice(explorer_lst)
        r, c = Compass.move_cell(row, col, maze_matrix, visited_matrix)
        if r is not None and c is not None:
            visited_matrix[r][c] = True
            explorer_lst.append((r, c))
        else:
            explorer_lst.remove((row, col))


def carve_fixed_pacman(maze_matrix: list[list[int]]) -> None:
    """Opens corner passages and a central corridor for imperfect mazes.

    Args:
        maze_matrix: 2D grid representing maze cell wall bitmasks.
    """
    height, width = len(maze_matrix), len(maze_matrix[0])

    if width >= 11 and height >= 9:
        center_row = height // 2
        center_col = width // 2
        for row in range(center_row - 2, center_row + 2):
            Compass.open_wall(row, center_col, Compass._S, maze_matrix)

    for row, col in [(0, 0), (0, width - 1),
                     (height - 1, 0), (height - 1, width - 1)]:
        if col == 0:
            Compass.open_wall(row, col, Compass._E, maze_matrix)
        if col == width - 1:
            Compass.open_wall(row, col, Compass._W, maze_matrix)
        if row == 0:
            Compass.open_wall(row, col, Compass._S, maze_matrix)
        if row == height - 1:
            Compass.open_wall(row, col, Compass._N, maze_matrix)


def carve_pacman(maze_matrix: list[list[int]]) -> None:
    """Carves a maze with no dead-end cells.

    Args:
        maze_matrix: 2D grid representing maze cell wall bitmasks.
    """
    height: int = len(maze_matrix)
    width: int = len(maze_matrix[0])

    carve_fixed_pacman(maze_matrix)

    for row in range(height):
        for col in range(width):
            walls_list: list[int] = []
            for d in [Compass._N, Compass._E, Compass._S, Compass._W]:
                if maze_matrix[row][col] & d:
                    walls_list.append(d)

            if len(walls_list) == 3:
                if (Compass._N in walls_list and
                   (row == 0 or maze_matrix[row - 1][col] == 15)):
                    walls_list.remove(Compass._N)
                if (Compass._E in walls_list and
                   (col == width - 1 or maze_matrix[row][col + 1] == 15)):
                    walls_list.remove(Compass._E)
                if (Compass._S in walls_list and
                   (row == height - 1 or maze_matrix[row + 1][col] == 15)):
                    walls_list.remove(Compass._S)
                if (Compass._W in walls_list and
                   (col == 0 or maze_matrix[row][col - 1] == 15)):
                    walls_list.remove(Compass._W)

                if len(walls_list) >= 1:
                    Compass.open_wall(row, col, random.choice(walls_list),
                                      maze_matrix)
