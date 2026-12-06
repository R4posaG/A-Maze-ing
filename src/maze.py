from .config import Config
import random
import numpy

class Maze:
    N = 1 << 0  # 0001
    E = 1 << 1  # 0010
    S = 1 << 2  # 0100
    W = 1 << 3  # 1000

    def __init__(self, configs: Config):
        self.width = configs.width
        self.height = configs.height
        self.entry = configs.entry
        self.exit = configs.exit
        self.perfect = configs.perfect

    def gen_direction() -> str:
        return random.choice([Maze.N, Maze.W])

    @staticmethod
    def generate_maze(self):
        maze = numpy.full((self.height, self.width), 15)
        for r in range(self.height):
            for c in range(self.width):
                if r == 0 and c == 0:
                    continue
                elif c == 0:
                    maze[r][c] &= ~random.choice([Maze.N, 0])
                elif r == 0:
                    maze[r][c] &= ~random.choice([0, Maze.W])
                else:
                    maze[r][c] &= ~Maze.gen_direction()
        return maze

