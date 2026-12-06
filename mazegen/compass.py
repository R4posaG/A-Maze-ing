import random


class Compass():
    """Wall-bitmasks and helpers for carving passages between maze cells."""
    _N: int = 1
    _E: int = 2
    _S: int = 4
    _W: int = 8

    _move_dir_dict: dict[int, tuple[int, int]] = {
        _N: (-1, 0),
        _E: (0, 1),
        _S: (1, 0),
        _W: (0, -1)
    }

    _oposite_dir_dict: dict[int, int] = {
        _N: _S,
        _S: _N,
        _E: _W,
        _W: _E
    }

    @staticmethod
    def find_possible_direction(row: int, col: int,
                                maze_matrix: list[list[int]],
                                visited_matrix: list[list[bool]]) -> list[int]:
        """Returns valid unvisited neighbor directions for a given cell.

        Args:
            row: Current cell row index.
            col: Current cell column index.
            maze_matrix: 2D grid representing maze cell wall bitmasks.
            visited_matrix: 2D grid tracking visited cells.

        Returns:
            A list of direction bitmask integers for unvisited neighbors.
        """
        possible_dir: list[int] = [
            Compass._N, Compass._E, Compass._S, Compass._W
        ]

        matrix_height = len(maze_matrix)
        matrix_width = len(maze_matrix[0])

        if row == 0 or visited_matrix[row - 1][col]:
            possible_dir.remove(Compass._N)
        if col == matrix_width - 1 or visited_matrix[row][col + 1]:
            possible_dir.remove(Compass._E)
        if row == matrix_height - 1 or visited_matrix[row + 1][col]:
            possible_dir.remove(Compass._S)
        if col == 0 or visited_matrix[row][col - 1]:
            possible_dir.remove(Compass._W)

        return possible_dir

    @staticmethod
    def open_wall(row: int, col: int, direction: int,
                  maze: list[list[int]]) -> tuple[int, int]:
        """Removes the wall and returns the neighbor's position.

        Args:
            row: Current cell row index.
            col: Current cell column index.
            direction: Bitmask representing the wall direction to open.
            maze: 2D grid representing maze cell wall bitmasks.

        Returns:
            A tuple of (row, col) coordinates for the neighboring cell.
        """
        r, c = Compass._move_dir_dict[direction]
        maze[row][col] &= ~direction
        maze[row + r][col + c] &= ~Compass._oposite_dir_dict[direction]

        return row + r, col + c

    @staticmethod
    def move_cell(row: int, col: int,
                  maze: list[list[int]],
                  visited_matrix: list[list[bool]] | None,
                  ) -> tuple[int | None, int | None]:
        """Opens the wall between a cell and its random valid neighbor.

        Args:
            row: Current cell row index.
            col: Current cell column index.
            maze: 2D grid representing maze cell wall bitmasks.
            visited_matrix: 2D grid tracking visited cells, or None if using
                pre-filtered surrounding walls.
            surrounding_walls: Pre-filtered list of direction bitmasks to
                choose from when visited_matrix is None.

        Returns:
            A tuple of (row, col) for the next cell, or (None, None) if no
            valid directions exist.
        """
        possible_d: list[int] | None = []
        possible_d = Compass.find_possible_direction(row, col, maze,
                                                     visited_matrix)
        if not possible_d:
            return (None, None)
        return Compass.open_wall(row, col, random.choice(possible_d), maze)
