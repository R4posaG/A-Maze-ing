import sys
from mazegen import AmazingError, MazeGenerator
from config import Config
from mazegen.compass import Compass


def main() -> None:
    """Parses configurations, runs the menu, and saves the maze."""
    try:
        if len(sys.argv) != 2:
            print("\033c")
            raise AmazingError("Missing file")
        configs = Config.read_config_file(sys.argv[1])
        mazegen = MazeGenerator(configs.width,
                                configs.height,
                                configs.perfect,
                                configs.entry,
                                configs.exit,
                                configs.seed,
                                configs.dfs)
        run_menu(mazegen)
        mazegen.save_maze(configs.output_file)
    except (AmazingError, OSError) as e:
        return print(f"\033c{str(e).strip()}\n", file=sys.stderr)


def run_menu(mazegen: MazeGenerator) -> None:
    """Handles the interactive menu.

    Args:
        mazegen: The MazeGenerator instance to interact with and render.
    """
    color_list: list[str] = ["90", "92", "93", "94", "97"]
    color_idx: int = 0
    show_path: bool = False

    msg: str = ""
    option: int = 1
    while option != 4:
        match option:
            case 1:
                msg = mazegen.generate_maze()
                show_path = False
            case 2:
                show_path = not show_path
                if show_path and not mazegen.path:
                    mazegen.solve_maze()
            case 3:
                color_idx = (color_idx + 1) % len(color_list)
            case _:
                pass

        render(mazegen, color_list[color_idx], show_path, True, msg)

        try:
            option = int(input("Option (1-4): "))
        except ValueError:
            option = 0
        except (EOFError, KeyboardInterrupt):
            option = 4

    render(mazegen, color_list[color_idx], show_path, False, msg)


def render(mazegen: MazeGenerator, color: str,
           show_path: bool, menu: bool, msg: str) -> None:
    """Clears the screen and prints the maze with its legend.

    Args:
        mazegen: The MazeGenerator instance containing the maze data.
        color: The ANSI color code string used for the maze walls.
        show_path: Whether to display the shortest path on the maze.
        menu: Whether to print the interactive menu below the maze.
    """
    print("\033c", end="")
    print_canvas(show_path, build_canvas(color, mazegen, show_path))
    print(f"\n{msg}")

    if not menu:
        return
    print(" ╭─                                                           ─╮\n"
          " │    =================== A-Maze-ing ======================    │\n"
          " │                                                             │\n"
          " │    1. Generate new maze       2. Show/Hide shortest path    │\n"
          " │                                                             │\n"
          " │    3. Change wall color       4. Quit n' Save               │\n"
          " │                                                             │\n"
          " ╰─                                                           ─╯\n"
          )


def build_canvas(color: str, mazegen: MazeGenerator,
                 show_path: bool = False) -> list[list[str]]:
    """Builds a 2D colored character grid representing the maze.

    Args:
        color: The ANSI color code string used for the maze walls.
        mazegen: The MazeGenerator instance with the maze layout and path.
        show_path: Whether to render the shortest path onto the canvas.

    Returns:
        A 2D list of ANSI-formatted strings representing the visual grid.
    """
    canvas_matrix: list[list[str]] = [
        [(f"\033[{color}m" + "██" + "\033[0m")
            for _ in range(multiplier(mazegen.width))]
        for _ in range(multiplier(mazegen.height))
    ]

    for r in range(mazegen.height):
        canvas_r = multiplier(r)
        for c in range(mazegen.width):
            canvas_c = multiplier(c)

            if (r, c) in mazegen.logo:
                if color != "97":
                    canvas_matrix[canvas_r][canvas_c] = (
                        "\033[99m" + "██" + "\033[0m")
                else:
                    canvas_matrix[canvas_r][canvas_c] = (
                        "\033[94m" + "██" + "\033[0m")
            elif (c, r) == mazegen.entry:
                canvas_matrix[canvas_r][canvas_c] = (
                    "\033[96m" + "██" + "\033[0m")
            elif (c, r) == mazegen.exit:
                canvas_matrix[canvas_r][canvas_c] = (
                    "\033[91m" + "██" + "\033[0m")
            elif mazegen.matrix[r][c] == 15:
                pass
            else:
                canvas_matrix[canvas_r][canvas_c] = "  "

            cell_value = mazegen.matrix[r][c]
            if not cell_value & Compass._N:
                canvas_matrix[canvas_r - 1][canvas_c] = "  "
            if not cell_value & Compass._E:
                canvas_matrix[canvas_r][canvas_c + 1] = "  "
            if not cell_value & Compass._S:
                canvas_matrix[canvas_r + 1][canvas_c] = "  "
            if not cell_value & Compass._W:
                canvas_matrix[canvas_r][canvas_c - 1] = "  "

    if show_path and len(mazegen.path) > 2:
        for c, r in mazegen.path[1:-1]:
            canvas_matrix[multiplier(r)][multiplier(c)] = (
                "\033[95m" + "██" + "\033[0m")

    return canvas_matrix


def multiplier(val: int) -> int:
    """Converts the maze matrix grid coordinate into a canvas-sized coordinate.

    Args:
        val: The row or column index in the logical maze grid.

    Returns:
        The corresponding index in the expanded visual canvas grid.
    """
    return (val * 2) + 1


def print_canvas(show_path: bool, canvas_matrix: list[list[str]]) -> None:
    """Outputs the maze canvas and its legend text.

    Args:
        path_len: Length of the shortest path (0 if hidden).
        canvas_matrix: The 2D list of strings representing the rendered maze.
    """
    for row in canvas_matrix:
        print("".join(row))

    print("\n\033[96m" + "██" + "\033[0m" + " Entry\t"
          "\033[91m" + "██" + "\033[0m" + " Exit\t\t"
          "\033[99m" + "██" + "\033[0m" + " 42 Logo\t", end="")

    if show_path:
        print("  \033[95m" + "██" + "\033[0m" + " Shortest Path", end="")


def change_algorithm(mazegen: MazeGenerator) -> None:
    """Toggles between DFS and Prim's generation algorithms and regenerates.

    Args:
        mazegen: The MazeGenerator instance whose algorithm will be toggled.
    """
    mazegen.dfs = not mazegen.dfs
    mazegen.generate_maze()


if __name__ == "__main__":
    main()
