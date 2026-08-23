"""Small terminal helpers for displaying an existing maze grid."""

NORTH = 1
EAST = 2
SOUTH = 4
WEST = 8
RESET = "\033[0m"
GREEN = "\033[32m"
RED = "\033[31m"
YELLOW = "\033[33m"
BLUE = "\033[34m"


def demo_grid(width: int, height: int) -> list[list[int]]:
    """Build a varied preview fixture without maze-generation logic."""
    grid = [[NORTH | EAST | SOUTH | WEST for _ in range(width)]
            for _ in range(height)]
    for y in range(height):
        for x in range(width):
            if x + 1 < width and (x * 17 + y * 31 + 7) % 11 in {0, 1, 3}:
                grid[y][x] &= ~EAST
                grid[y][x + 1] &= ~WEST
            if y + 1 < height and (x * 29 + y * 13 + 5) % 13 in {0, 2, 5}:
                grid[y][x] &= ~SOUTH
                grid[y + 1][x] &= ~NORTH
    return grid


def render_maze(grid: list[list[int]], entry=None, exit=None, path=None,
                color=True) -> str:
    """Render wall masks as a simple text maze.

    The generator owns the grid. This module only turns it into terminal text.
    """
    if not grid or not grid[0]:
        return ""
    path = set(path or [])
    lines = []
    for y, row in enumerate(grid):
        top = ""
        middle = ""
        for x, cell in enumerate(row):
            north = "---" if cell & NORTH else "   "
            west = "|" if cell & WEST else " "
            if color and cell & NORTH:
                north = f"{BLUE}{north}{RESET}"
            if color and cell & WEST:
                west = f"{BLUE}{west}{RESET}"
            top += "+" + north
            marker = " "
            if (x, y) in path:
                marker = "*"
            if (x, y) == entry:
                marker = "E"
                if color:
                    marker = f"{GREEN}{marker}{RESET}"
            elif (x, y) == exit:
                marker = "X"
                if color:
                    marker = f"{RED}{marker}{RESET}"
            elif (x, y) in path and color:
                marker = f"{YELLOW}{marker}{RESET}"
            middle += west + f" {marker} "
        east = "|" if row[-1] & EAST else " "
        if color and row[-1] & EAST:
            east = f"{BLUE}{east}{RESET}"
        lines.extend((top + "+", middle + east))
    bottom = "---+" * len(grid[0])
    if color:
        bottom = bottom.replace("---", f"{BLUE}---{RESET}")
    lines.append("+" + bottom)
    return "\n".join(lines)


def format_output(grid: list[list[int]], entry, exit, solution="") -> str:
    """Format an existing maze for the configured output file."""
    rows = ["".join(f"{cell:X}" for cell in row) for row in grid]
    rows.extend((f"{entry[0]},{entry[1]}", f"{exit[0]},{exit[1]}", solution))
    return "\n".join(rows) + "\n"


def write_output(filename: str, grid: list[list[int]], entry, exit,
                 solution="") -> None:
    """Write supplied maze data to the configured output file."""
    with open(filename, "w", encoding="utf-8") as output:
        output.write(format_output(grid, entry, exit, solution))


def read_output(filename: str):
    """Read hexadecimal maze rows and metadata from an output file."""
    with open(filename, encoding="utf-8") as output:
        lines = output.read().splitlines()
    coordinate_line = next(index for index, line in enumerate(lines)
                           if line.count(",") == 1)
    grid = [[int(cell, 16) for cell in row.strip()]
            for row in lines[:coordinate_line] if row.strip()]
    entry = tuple(int(value) for value in lines[coordinate_line].split(","))
    exit = tuple(int(value) for value in lines[coordinate_line + 1].split(","))
    solution = lines[coordinate_line + 2] if len(lines) > coordinate_line + 2 else ""
    return grid, entry, exit, solution


def solution_path(entry, solution: str):
    """Turn saved solution directions into cells for terminal markers."""
    moves = {"N": (0, -1), "E": (1, 0), "S": (0, 1), "W": (-1, 0)}
    path = [entry]
    x, y = entry
    for direction in solution:
        dx, dy = moves[direction]
        x, y = x + dx, y + dy
        path.append((x, y))
    return path


def refresh_once(make_grid, entry=None, exit=None, path=None) -> str:
    """Generate one supplied grid and return an ANSI-redrawn screen."""
    grid = make_grid()
    return "\033[2J\033[H" + render_maze(grid, entry, exit, path)


def run_refresh(make_grid, entry=None, exit=None, path=None,
                input_fn=input, output_fn=print) -> None:
    """Keep refreshing until the user enters q."""
    while True:
        output_fn(refresh_once(make_grid, entry, exit, path))
        if input_fn().strip().lower() == "q":
            return
