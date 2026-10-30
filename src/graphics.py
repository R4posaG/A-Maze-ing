# import sys
# import mlx
# import numpy
# from .config import Config
# from src import Compass


# def close_program(context_lst: list) -> int:
#     m, mlx_ptr, win_ptr = context_lst[0], context_lst[1], context_lst[2]
#     print("Closed!?")
#     m.mlx_destroy_window(mlx_ptr, win_ptr)
#     m.mlx_loop_exit(mlx_ptr)
#     sys.exit(0)


# def handle_keypress(keycode: int, context_lst: list) -> int:
#     if keycode in (65307, 53):
#         close_program(context_lst)
#     return 0


# def draw_color(img_data, line_len, x, y, color: tuple[int, int, int, int]) -> None:
#     idx = (y * line_len) + (x * 4) #4 bytes (BGRA)

#     if 0 <= idx < len(img_data) - 4:
#         img_data[idx + 0] = color[0]
#         img_data[idx + 1] = color[1]
#         img_data[idx + 2] = color[2]
#         img_data[idx + 3] = color[3]


# def draw_maze(context_lst: list) -> int:
#     m, mlx_ptr, win_ptr, img_ptr, matrix = context_lst

#     m.mlx_clear_window(mlx_ptr, win_ptr)

#     img_data, bpp, line_len, endian = m.mlx_get_data_addr(img_ptr)
    
#     matrix_height = len(matrix) - 1
#     matrix_width = len(matrix[0]) - 1
#     cell_size = matrix_width * 2

#     #4 bytes (BGRA)
#     color: tuple[int, int, int, int] = (0,255,0,255) 

#     for row in range(matrix_height):
#         for col in range(matrix_width):

#             cell_x = col * cell_size
#             cell_y = row * cell_size

#             cell_value = matrix[row][col]

#             if cell_value & Compass._N:
#                 for x in range(cell_x, cell_x + cell_size):
#                     draw_color(img_data, line_len, x, cell_y, color)

#             if cell_value & Compass._E:
#                 for y in range(cell_y, cell_y + cell_size):
#                     draw_color(img_data, line_len, cell_x + cell_size - 1, y, color)

#             if cell_value & Compass._S:
#                 for x in range(cell_x, cell_x + cell_size):
#                     draw_color(img_data, line_len, x, cell_y + cell_size - 1, color)

#             if cell_value & Compass._W:
#                 for y in range(cell_y, cell_y + cell_size):
#                     draw_color(img_data, line_len, cell_x, y, color)

#     m.mlx_put_image_to_window(mlx_ptr, win_ptr, img_ptr, cell_size, cell_size)

#     return 0

# def render_frame(maze_matrix: numpy.ndarray):
#     m = mlx.Mlx()

#     mlx_ptr = m.mlx_init()
#     if not mlx_ptr:
#         print("Error: Could not connect to graphics server")
#         sys.exit(1)

#     matrix_height = len(maze_matrix)
#     matrix_width = len(maze_matrix[0])

#     win_ptr = m.mlx_new_window(mlx_ptr, width=matrix_width*45, height=matrix_height*45, title="A-maze-ing")
#     img_ptr = m.mlx_new_image(mlx_ptr, width=matrix_width*45, height=matrix_height*45)

#     context_lst = [m, mlx_ptr, win_ptr, img_ptr, maze_matrix]

#     m.mlx_key_hook(win_ptr, handle_keypress, context_lst)
#     m.mlx_hook(win_ptr, 17, 0, close_program, context_lst)
#     m.mlx_loop_hook(mlx_ptr, draw_maze, context_lst)

#     m.mlx_loop(mlx_ptr)








# # back_up

# # def draw_maze(context_lst: list) -> int:
# #     m, mlx_ptr, win_ptr, img_ptr, maze_matrix = context_lst

# #     m.mlx_clear_window(mlx_ptr, win_ptr)

# #     img_data, bpp, line_len, endian = m.mlx_get_data_addr(img_ptr)
    
# #     matrix_height = len(maze_matrix)
# #     matrix_width = len(maze_matrix[0])
# #     cell_size = matrix_width * 3

# #     for row in range(matrix_height):
# #         for col in range(matrix_width):

# #             cell_x = col * cell_size
# #             cell_y = row * cell_size

# #             cell_value = maze_matrix[row][col]

# #             if cell_value & 1:
# #                 for x in range(cell_x, cell_x + cell_size):
# #                     draw_square(img_data, line_len, x, cell_y)

# #             if cell_value & 2:
# #                 for y in range(cell_y, cell_y + cell_size):
# #                     draw_square(img_data, line_len, cell_x + cell_size - 1, y)

# #             if cell_value & 4:
# #                 for x in range(cell_x, cell_x + cell_size):
# #                     draw_square(img_data, line_len, x, cell_y + cell_size - 1)
            
# #             if cell_value & 8:
# #                 for y in range(cell_y, cell_y + cell_size):
# #                     draw_square(img_data, line_len, cell_x, y)

# #     m.mlx_put_image_to_window(mlx_ptr, win_ptr, img_ptr, cell_size, cell_size)

# #     return 0