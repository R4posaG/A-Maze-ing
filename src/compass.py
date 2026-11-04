import random
from typing import Final


class Compass():
    _N: Final[int] = 1 #0001
    _E: Final[int] = 2 #0010
    _S: Final[int] = 4 #0100
    _W: Final[int] = 8 #1000

    _move_dir_dict: dict[int, tuple[int, int]] = {
        _N:(-1, 0), 
        _E:(0, 1), 
        _S:(1, 0), 
        _W:(0, -1)}

    _oposite_dir_dict: dict[int, int] = {
        _N: _S,
        _S: _N,
        _E: _W,
        _W: _E
    }

    @staticmethod
    def find_possible_direction(row: int, col: int, maze_matrix: list[list[int]], visited_matrix: list[list[bool]]) -> list[int]:
        possible_dir: list[int] = [Compass._N, Compass._E, Compass._S, Compass._W]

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
