
# class Maze():
#     def __init__(self):
#         pass

# rich

import sys
import mlx
import numpy
import random


def close_program(context_lst: list) -> int:
    m, mlx_ptr, win_ptr = context_lst[0], context_lst[1], context_lst[2]
    print("Closed!?")
    m.mlx_destroy_window(mlx_ptr, win_ptr)
    m.mlx_loop_exit(mlx_ptr)
    sys.exit(0)


def handle_keypress(keycode: int, context_lst: list) -> int:
    if keycode in (65307, 53):
        close_program(context_lst)
    return 0


def draw_pixel_to_image(img_data, line_len, x, y):
    idx = (y * line_len) + (x * 4) #4 bytes (RGBA)

    if 0 <= idx < len(img_data) - 4:
        img_data[idx] = 0
        img_data[idx + 1] = 255
        img_data[idx + 2] = 0
        img_data[idx + 3] = 255


def draw_north_wall(context_list: list) -> None:
    img_data, line_len, cell_x, cell_y, cell_size = context_list
    for x in range(cell_x, cell_x + cell_size):
        draw_pixel_to_image(img_data, line_len, x, cell_y)


def draw_east_wall(context_list: list) -> None:
    img_data, line_len, cell_x, cell_y, cell_size = context_list
    for y in range(cell_y, cell_y + cell_size):
        draw_pixel_to_image(img_data, line_len, cell_x + cell_size - 1, y)


def draw_south_wall(context_list: list) -> None:
    img_data, line_len, cell_x, cell_y, cell_size = context_list
    for x in range(cell_x, cell_x + cell_size):
        draw_pixel_to_image(img_data, line_len, x, cell_y + cell_size - 1)


def draw_west_wall(context_list: list) -> None:
    img_data, line_len, cell_x, cell_y, cell_size = context_list
    for y in range(cell_y, cell_y + cell_size):
        draw_pixel_to_image(img_data, line_len, cell_x, y)


def render_frame(context_lst: list) -> int:
    m, mlx_ptr, win_ptr, img_ptr, matrix = context_lst

    m.mlx_clear_window(mlx_ptr, win_ptr)

    img_data, bpp, line_len, endian = m.mlx_get_data_addr(img_ptr)
    
    cell_size = 30
    margin = 4 #bytes
    matrix_height = len(matrix)
    matrix_width = len(matrix[0])

    for row in range(matrix_height):
        for col in range(matrix_width):
            cell_value = matrix[row][col]

            cell_x = col * (cell_size + margin)
            cell_y = row * (cell_size + margin)

            draw_north_wall([img_data, line_len, cell_x, cell_y, cell_size])

            draw_east_wall([img_data, line_len, cell_x, cell_y, cell_size])

            draw_south_wall([img_data, line_len, cell_x, cell_y, cell_size])

            draw_west_wall([img_data, line_len, cell_x, cell_y, cell_size])

    m.mlx_put_image_to_window(mlx_ptr, win_ptr, img_ptr, 0, 0)

    return 0


def draw_maze(height: int, width: int):
    m = mlx.Mlx()

    mlx_ptr = m.mlx_init()
    if not mlx_ptr:
        print("Error: Could not connect to graphics server")
        sys.exit(1)

    win_ptr = m.mlx_new_window(mlx_ptr, width=700, height=500, title="A-maze-ing")
    img_ptr = m.mlx_new_image(mlx_ptr, 700, 500)

    matrix = numpy.random.randint(15, 16, size=(height, width))

    context_lst = [m, mlx_ptr, win_ptr, img_ptr, matrix]

    m.mlx_key_hook(win_ptr, handle_keypress, context_lst)
    m.mlx_hook(win_ptr, 17, 0, close_program, context_lst)
    m.mlx_loop_hook(mlx_ptr, render_frame, context_lst)

    m.mlx_loop(mlx_ptr)
