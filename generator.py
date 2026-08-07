from a_maze_ing import Configuration

N = 1
E = 2
S = 4
W = 8

DIRECTIONS: dict[str, tuple[int, int, int, int]] = {
    "N": (0, -1, N, S),
    "E": (1, 0, E, W),
    "S": (0, 1, S, N),
    "W": (-1, 0, W, E),
    }

class MazeGenerator:
    def __init__(self, config: Configuration):
        self.config = config
        self.width = config.width
        self.height = config.height
        self.grid = [[15 for _ in range(self.width)] for _ in range(self.height)]
        self.visited = [[False for _ in range(self.width)] for _ in range(self.height)]