from a_maze_ing import Configuration
import random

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


    def _remove_wall(self, x: int, y: int, direction: str) -> None:
        """Removes the wall in `direction` from (x, y) and the opposite wall in the neighbor."""
        dx, dy, current_bit, neighbor_bit = DIRECTIONS[direction]
        nx, ny = x + dx, y + dy
        self.grid[y][x] &= ~current_bit
        self.grid[ny][nx] &= ~neighbor_bit


    def _get_neighbors(self, x: int, y: int) -> list[tuple[int, int, str]]:
        neighbors = []
        for direction, (dx, dy, _, _) in DIRECTIONS.items():
            nx = x + dx
            ny = y + dy
            if 0 <= nx < self.width and 0 <= ny < self.height:
                neighbors.append((nx, ny, direction))
        return neighbors