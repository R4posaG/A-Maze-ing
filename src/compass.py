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

    def next_direction(self, directions: list[int]) -> int:
        return random.choice(directions)
