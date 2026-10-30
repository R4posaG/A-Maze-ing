from src import Config, Compass, carve_perfect, carve_pacman



def print_maze(maze_height: int, maze_width: int, maze_matrix: list[list[int]]) -> None:

    canvas_height = (maze_height * 2) + 1
    canvas_width = (maze_width * 2) + 1
    
    canvas_matrix: list[list[str]] = [["██" for c in range(canvas_width)] for r in range(canvas_height)]

    for r in range(maze_height):
        canvas_r = (r * 2) + 1
        for c in range(maze_width):
            canvas_c = (c * 2) + 1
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

    for r in range(canvas_height):
        for c in range(canvas_width):
            print(canvas_matrix[r][c], end="")
        print()




def main() -> None:
    try:
        configs = Config.read_config_file("config.txt")

        while(True):
            print("\033c", end="")
            print("\n=== A-Maze-ing ===\n")
        
            maze_matrix: list[list[int]] = [[15 for c in range(configs.width)] for r in range(configs.height)]
            visited_matrix: list[list[bool]] = [[False for c in range(configs.width)] for r in range(configs.height)]

            if configs.perfect:
                carve_perfect(maze_matrix, visited_matrix)

            else:
                carve_pacman(maze_matrix, visited_matrix)

            print_maze(configs.height, configs.width, maze_matrix)

            print("\n0 - Exit"
                  "\n1 - New maze\n")
            comand = int(input("Select an Option: "))
            if comand == 0:
                print("\nByee... See you soon!\n")
                break

    
    except ValueError as e:
        print(f"Caught A-maze-ING error: {e}")



if __name__ == "__main__":
    main()
