from a_maze_ing import Configuration
import random
from collections import deque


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
        self.grid = [
            [15 for _ in range(self.width)] for _ in range(self.height)]
        self.visited = [
            [False for _ in range(self.width)] for _ in range(self.height)]

    def _remove_wall(self, x: int, y: int, direction: str) -> None:
        """Removes the wall in `direction` from (x, y) and the opposite wall
        in the neighbor."""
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

    def _check_3x3(self, cx: int, cy: int) -> bool:
        """" Checks if the 3x3 area from the top left corner x, y
        is completly open return true if it is open"""
        if cx < 0 or cy < 0 or cx + 2 >= self.width or cy + 2 >= self.height:
            return False
        for y in range(cy, cy + 3):
            for x in range(cx, cx + 2):
                if (self.grid[y][x] & E) != 0:
                    return False
        for y in range(cy, cy + 2):
            for x in range(cx, cx + 3):
                if (self.grid[y][x] & S) != 0:
                    return False
        return True

    def _creates_3x3_open_space(self, x: int, y: int, direction: str) -> bool:
        """Simulates wall removal to check if
        it creates an illegal 3x3 open space."""
        dx, dy, current_bit, neighbor_bit = DIRECTIONS[direction]
        nx, ny = x + dx, y + dy
        self.grid[y][x] &= ~current_bit
        self.grid[ny][nx] &= ~neighbor_bit
        creates_3x3 = False
        min_cx = min(x, nx) - 2
        max_cx = max(x, nx)
        min_cy = min(y, ny) - 2
        max_cy = max(y, ny)

        for cy in range(min_cy, max_cy + 1):
            for cx in range(min_cx, max_cx + 1):
                if self._check_3x3(cx, cy):
                    creates_3x3 = True
                    break
            if creates_3x3:
                break
            self.grid[y][x] |= current_bit
        self.grid[ny][nx] |= neighbor_bit
        return creates_3x3

    def _apply_42_mask(self) -> None:
        """Masks out cells in the center to form a solid '42' pattern."""
        if self.width < 15 or self.height < 10:
            print("Warning: Maze too small to render '42' pattern.")
            return
        cx, cy = self.width // 2, self.height // 2
        pattern_offsets = [
            # Digit 4
            (-5, -2), (-5, -1), (-5, 0),
            (-4, 0), (-3, 0),
            (-3, -2), (-3, -1), (-3, 1), (-3, 2),
            # Digit 2
            (1, -2), (2, -2), (3, -2),
            (3, -1), (3, 0), (2, 0), (1, 0),
            (1, 1), (1, 2), (2, 2), (3, 2),
        ]

        for dx, dy in pattern_offsets:
            x, y = cx + dx, cy + dy
            if 0 <= x < self.width and 0 <= y < self.height:
                self.visited[y][x] = True

    def _run_prims(self) -> None:
        """Generates a perfect maze spanning tree
          using Randomized Prim's Algorithm."""
        start_x, start_y = self.config.entry
        self.visited[start_y][start_x] = True
        walls: list[tuple[int, int, str]] = []
        for nx, ny, direction in self._get_neighbors(start_x, start_y):
            if not self.visited[ny][nx]:
                walls.append((start_x, start_y, direction))
        while walls:
            rand_index = random.randint(0, len(walls) - 1)
            x, y, direction = walls.pop(rand_index)
            dx, dy, _, _ = DIRECTIONS[direction]
            nx, ny = x + dx, y + dy
            if not self.visited[ny][nx]:
                self._remove_wall(x, y, direction)
                self.visited[ny][nx] = True
                for nnx, nny, n_dir in self._get_neighbors(nx, ny):
                    if not self.visited[nny][nnx]:
                        walls.append((nx, ny, n_dir))

    def _add_loops(self, extra_wall_ratio: float = 0.05) -> None:
        """Randomly removes extra interior walls to create loops in non-perfect
        mazes.param extra_wall_ratio: Percentage of remaining candidate walls
        to remove. """
        candidates: list[tuple[int, int, str]] = []

        for y in range(self.height):
            for x in range(self.width):
                if self.visited[y][x] and self.grid[y][x] == 15:
                    continue
                for direction in ["E", "S"]:
                    dx, dy, current_bit, _ = DIRECTIONS[direction]
                    nx, ny = x + dx, y + dy
                    if 0 <= nx < self.width and 0 <= ny < self.height:
                        if self.visited[ny][nx] and self.grid[ny][nx] == 15:
                            continue
                        if (self.grid[y][x] & current_bit) != 0:
                            candidates.append((x, y, direction))
        random.shuffle(candidates)
        num_to_remove = int(len(candidates) * extra_wall_ratio)
        removed_count = 0
        for x, y, direction in candidates:
            if removed_count >= num_to_remove:
                break
            if not self._creates_3x3_open_space(x, y, direction):
                self._remove_wall(x, y, direction)
                removed_count += 1

    def generate(self) -> None:
        """Executes the full maze generation process."""
        if self.config.seed is not None:
            random.seed(self.config.seed)
        self._apply_42_mask()
        self._run_prims()

    def get_hex_grid(self) -> list[str]:
        """Converts the integer grid into hexadecimal strings, one per row."""
        hex_rows: list[str] = []
        for row in self.grid:
            row_str = "".join(format(cell, "X") for cell in row)
            hex_rows.append(row_str)
        return hex_rows

    def save_output_file(self, filename: str, path_str: str) -> None:
        """Writes the generated maze and solution to the output file."""
        with open(filename, "w", encoding="utf-8") as f:
            # 1. Write the hex grid row by row
            for row_str in self.get_hex_grid():
                f.write(f"{row_str}\n")
            f.write("\n")
            f.write(f"{self.config.entry[0]},{self.config.entry[1]}\n")
            f.write(f"{self.config.exit[0]},{self.config.exit[1]}\n")
            f.write(f"{path_str}\n")

    def solve_bfs(self) -> str:
        """
        Finds the shortest path from ENTRY to EXIT using Breadth-First Search
        Returns:str: A string of directions representing the shortest path."""
        start_x, start_y = self.config.entry
        exit_x, exit_y = self.config.exit
        if (start_x, start_y) == (exit_x, exit_y):
            return ""
        queue: deque[tuple[int, int, str]] = deque([(start_x, start_y, "")])
        visited: set[tuple[int, int]] = {(start_x, start_y)}
        while queue:
            x, y, path = queue.popleft()
            for direction, (dx, dy, current_bit, _) in DIRECTIONS.items():
                if (self.grid[y][x] & current_bit) == 0:
                    nx, ny = x + dx, y + dy
                    if 0 <= nx < self.width and 0 <= ny < self.height:
                        if (nx, ny) not in visited:
                            new_path = path + direction
                            if (nx, ny) == (exit_x, exit_y):
                                return new_path
                            visited.add((nx, ny))
                            queue.append((nx, ny, new_path))
        return ""
