from .carver import (carve_42, carve_perfect_dfs,
                     carve_perfect_prims, carve_pacman)
from .solver import find_path
from .error import AmazingError


class MazeGenerator():
    """Generates, solves, and saves a 2D bitmask maze."""

    def __init__(self,
                 width: int,
                 height: int,
                 perfect: bool,
                 entry: tuple[int, int],
                 exit: tuple[int, int],
                 seed: int | None = None,
                 dfs: bool | None = True
                 ) -> None:
        """Initializes maze parameters and generates the initial maze.

        Args:
            width: Number of columns in the maze grid.
            height: Number of rows in the maze grid.
            perfect: Whether the maze should have a single unique path.
            entry: Starting (x, y) coordinates in the maze.
            exit: Target (x, y) coordinates in the maze.
            seed: Optional random seed for reproducible maze generation.
            dfs: Whether to use DFS (True) or Prim's algorithm (False).
        """
        self.width = width
        self.height = height
        self.perfect = perfect
        self.entry = entry
        self.exit = exit
        self.seed = seed
        self.dfs = dfs if dfs is not None else True
        self.matrix: list[list[int]] = []
        self.path: list[tuple[int, int]] = []
        self.logo: list[tuple[int, int]] = []

        if ((self.seed is not None and self.seed < 0) or
           self.width <= 0 or self.height <= 0 or
           0 > self.entry[0] > self.width or
           0 > self.entry[1] > self.height or
           0 > self.exit[0] > self.width or
           0 > self.exit[1] > self.height):
            raise AmazingError("Invalid entry.")

    def generate_maze(self) -> str:
        """Carves the maze grid using DFS or Prim's algorithm."""
        self.path = []

        self.matrix = [
            [15 for _ in range(self.width)]
            for _ in range(self.height)]
        visited_matrix: list[list[bool]] = [
            [False for _ in range(self.width)]
            for _ in range(self.height)]

        msg: str = ""
        if (self.width < 11 or self.height < 9):
            msg = "\n\nWarning: Maze size too small for logo."

        else:
            self.logo = carve_42(visited_matrix)

            message: str = "Update coordinates and run the program again.\n"
            if (self.entry[1], self.entry[0]) in self.logo:
                raise AmazingError("Entry point inside 42 logo! " + message)
            if (self.exit[1], self.exit[0]) in self.logo:
                raise AmazingError("Exit point inside 42 logo! " + message)

        if self.dfs:
            carve_perfect_dfs(self.seed, self.matrix, visited_matrix)
        else:
            carve_perfect_prims(self.seed, self.matrix, visited_matrix)

        if not self.perfect:
            carve_pacman(self.matrix)

        return msg

    def solve_maze(self) -> None:
        """Computes the shortest path between entry and exit coordinates."""
        self.path = find_path(self.entry, self.exit, self.matrix)

    def save_maze(self, output_file: str) -> None:
        """Writes the hexadecimal maze grid, coordinates, and path to a file.

        Args:
            output_file: File path where the maze data will be saved.
        """
        print(f"Your maze has been saved to '{output_file}'. Bye!!\n")

        with open(output_file, "w") as file:

            for row in range(self.height):
                for col in range(self.width):
                    file.write(f"{self.matrix[row][col]:x}")
                file.write("\n")
            file.write("\n")

            file.write(f"{self.entry[0]},{self.entry[1]}\t\t# entry (x,y)\n")
            file.write(f"{self.exit[0]},{self.exit[1]}\t\t# exit (x,y)\n")

            if len(self.path) == 0:
                self.solve_maze()

            for idx in range(len(self.path[:-1])):
                col_dif: int = self.path[idx + 1][0] - self.path[idx][0]
                row_dif: int = self.path[idx + 1][1] - self.path[idx][1]

                if row_dif > 0:
                    file.write("S")
                elif row_dif < 0:
                    file.write("N")
                elif col_dif > 0:
                    file.write("E")
                else:
                    file.write("W")
            file.write("\n")
