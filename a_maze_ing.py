from src import Config, Compass, carve_42, carve_perfect, carve_pacman, find_path
import time


def build_canvas(configs: Config, maze_matrix: list[list[int]], logo_list: list[tuple[int, int]]) -> list[list[str]]:

    def multiplier(val: int) -> int:
        return (val * 2) + 1

    canvas_width = multiplier(configs.width)
    canvas_height = multiplier(configs.height)
    
    canvas_matrix: list[list[str]] = [[("\033[94m" + "██" + "\033[0m") for c in range(canvas_width)] for r in range(canvas_height)]

    for r in range(configs.height):
        canvas_r = multiplier(r)
        for c in range(configs.width):
            canvas_c = multiplier(c)

            if (r,c) in logo_list:
                canvas_matrix[canvas_r][canvas_c] = "\033[97m" + "██" + "\033[0m"
            elif (c,r) == configs.entry:
                canvas_matrix[multiplier(configs.entry[1])][multiplier(configs.entry[0])] = "\033[93m" + "██" + "\033[0m"
            elif (c,r) == configs.exit:
                canvas_matrix[multiplier(configs.exit[1])][multiplier(configs.exit[0])] = "\033[92m" + "██" + "\033[0m"
            else:
                canvas_matrix[canvas_r][canvas_c] = "  "

            cell_value = maze_matrix[r][c]
            if (cell_value & Compass._N) == 0:
                canvas_matrix[canvas_r - 1][canvas_c] = "  "
            if (cell_value & Compass._E) == 0:
                canvas_matrix[canvas_r][canvas_c + 1] = "  "
            if (cell_value & Compass._S) == 0:
                canvas_matrix[canvas_r + 1][canvas_c] = "  "
            if (cell_value & Compass._W) == 0:
                canvas_matrix[canvas_r][canvas_c - 1] = "  "

    return canvas_matrix


def print_canvas(canvas_matrix: list[list[str]]) -> None:
    for r in range(len(canvas_matrix)):
        for c in range(len(canvas_matrix[0])):
            print(canvas_matrix[r][c], end="")
        print()


def print_path_canvas(canvas_matrix: list[list[str]], path_list: list[tuple[int,int]]) -> None:
    
    for c, r in path_list:
        canvas_matrix[(r * 2) + 1][(c * 2) + 1] = "\033[95m" + "██" + "\033[0m"

    print_canvas(canvas_matrix)


def main() -> None:
    try:
        configs = Config.read_config_file("config.txt")
        switch: bool = True
        comand = 1
        while comand != 0:
            print("\033c", end="")
            print("\n=== A-Maze-ing ===\n")

            match comand:
                case 1:
                    maze_matrix: list[list[int]] = [[15 for c in range(configs.width)] for r in range(configs.height)]
                    visited_matrix: list[list[bool]] = [[False for c in range(configs.width)] for r in range(configs.height)]

                    logo_list: list[tuple[int, int]] = []
                    if configs.width >= 11 and configs.height >= 9:
                        logo_list = carve_42(visited_matrix)
                        if (configs.entry[1], configs.entry[0]) in logo_list:
                            raise ValueError("Entry point inside 42 logo!")
                        if (configs.exit[1],configs.exit[0]) in logo_list:
                            raise ValueError("Exit point inside 42 logo!")

                    if configs.perfect:
                        carve_perfect(configs.entry, maze_matrix, visited_matrix)
                    else:
                        carve_pacman(configs.entry, maze_matrix, visited_matrix)

                    canvas_matrix: list[list[str]] = build_canvas(configs, maze_matrix, logo_list)
                    print_canvas(canvas_matrix)
                    switch = True

                case 2:
                    copy_canvas = [r.copy() for r in canvas_matrix]
                    if switch:
                        path_list: list[tuple[int,int]] = find_path(configs, maze_matrix)
                        print_path_canvas(copy_canvas, path_list[1:-1])
                        switch = False
                    else:
                        print_canvas(canvas_matrix)
                        switch = True

                case _:
                    continue

            print("\n0 - Exit"
                  "\n1 - New maze"
                  "\n2 - Show|Hide path")

            comand = int(input("\nSelect an Option: "))

    except ValueError as e:
        print(f"Caught A-maze-ING error: {e}")



if __name__ == "__main__":
    main()
    
    