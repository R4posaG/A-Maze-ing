from src.config import Config
import numpy
import random


"""
import mlx


def close_program(param: list) -> int:
    # Fecha a janela de forma limpa e encerra o programa sem crashar.
    # param[0] é o objeto m, param[1] é o win_ptr
    m, win_ptr = param[0], param[1]
    print("\n👋 A fechar a janela e a terminar o programa...")
    m.mlx_destroy_window(m.mlx_init(), win_ptr)
    sys.exit(0)


def handle_keyboard(keycode: int, param: list) -> int:
    # Gere as teclas premidas. No Linux/WSL, a tecla ESC costuma ser a 65307.
    # ESC keycodes comuns: 65307 (Linux/WSL) ou 53 (macOS)
    if keycode in (65307, 53):
        close_program(param)
    return 0

def generate_window() -> None:
    try:
        title = "A-Maze-ing"
        # 1. Instanciar o motor gráfico (chama o construtor vazio)
        m = mlx.Mlx()
        # 2. Inicializar o ponteiro interno da MLX
        mlx_ptr = m.mlx_init()
        if not mlx_ptr:
            print("Erro: Falha ao executar mlx_init().", file=sys.stderr)
            sys.exit(1)
        # 3. Criar a janela gráfica
        # Parâmetros: (mlx_ptr, largura, altura, título)
        # Exemplo: Janela de 640x480 píxeis
        win_ptr = m.mlx_new_window(mlx_ptr, 640, 480, title)
        # Criamos uma lista para passar os ponteiros como parâmetro para as funções de fecho
        ctx = [m, win_ptr]
        # 1. Gancho para o botão "X" da janela (Evento 17 = DestroyNotify no X11)
        # O terceiro parâmetro é a máscara do evento (0 no Linux para este evento)
        m.mlx_hook(win_ptr, 17, 0, close_program, ctx)

        # 2. Gancho para o teclado (Capturar a tecla ESC)
        m.mlx_key_hook(win_ptr, handle_keyboard, ctx)

        # Exemplo rápido: Pinta um píxel vermelho no centro para testar
        m.mlx_pixel_put(mlx_ptr, win_ptr, 320, 240, 0x00FF0000)

        m.mlx_loop_exit(mlx_ptr)

        m.mlx_destroy_window(mlx_ptr, win_ptr)

        m.mlx_loop(mlx_ptr)
    except Exception as e:
        print(f"Erro no motor gráfico: {e}", file=sys.stderr)
        sys.exit(1)
"""

class Maze():
    north = 1
    east = 2
    south = 4
    west = 8


def gen_direction() -> str:
    return random.choice(["N", "E", "S", "W"])


def generate_maze(configs: Config) -> None:

    path_list: list[tuple[int,int]] = []

    matrix = numpy.random.randint(15, 16, size=(configs.height, configs.width))
    entry_r, entry_c = configs.entry
    exit_r, exit_c = configs.exit

    path_list.append((entry_r, entry_c))

    for r in matrix:
        print(r)
    print()
         #entry_r+1 != exit_r or entry_c != exit_c ?
    while entry_r+1 < configs.height:
        next_cell = gen_direction()
        while ((entry_r == 0 and next_cell == "N")
            or (entry_r == configs.height - 1 and next_cell == "S")
            or (entry_c == 0 and next_cell == "W" )
            or (entry_c == configs.width - 1 and next_cell == "E")):
            next_cell = gen_direction()

        if next_cell == "N":
            if tuple((entry_r - 1, entry_c)) not in path_list:
                matrix[entry_r][entry_c] &= ~Maze.north
                entry_r -= 1
                matrix[entry_r][entry_c] &= ~Maze.south
                path_list.append((entry_r, entry_c))

        elif next_cell == "E":
            if tuple((entry_r, entry_c + 1)) not in path_list:
                matrix[entry_r][entry_c] &= ~Maze.east
                entry_c += 1
                matrix[entry_r][entry_c] &= ~Maze.west
                path_list.append((entry_r, entry_c))

        elif next_cell == "S":
            if tuple((entry_r + 1, entry_c)) not in path_list:
                matrix[entry_r][entry_c] &= ~Maze.south
                entry_r += 1
                matrix[entry_r][entry_c] &= ~Maze.north
                path_list.append((entry_r, entry_c))

        else: #next_cell == "W"
            if tuple((entry_r, entry_c -1)) not in path_list:
                matrix[entry_r][entry_c] &= ~Maze.west
                entry_c -= 1
                matrix[entry_r][entry_c] &= ~Maze.east
                path_list.append((entry_r, entry_c))


    print(path_list, end="\n\n")

    for r in matrix:
        print(r)
    print()


def main() -> None:
    print("\n\n=== A-Maze-ing ===\n\n")

    try:
        configs = Config.read_config_file("config.txt")
    except ValueError as e:
        print(f"Caught ValueError: {e}")

    generate_maze(configs)

    # print(configs.KEYS)

    # generate_window()


if __name__ == "__main__":
    main()
