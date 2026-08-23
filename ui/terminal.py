"""Small terminal helpers for displaying an existing maze grid."""

NORTH = 1
EAST = 2
SOUTH = 4
WEST = 8


def demo_grid(width: int, height: int) -> list[list[int]]:
    """Build a simple preview corridor without maze-generation logic."""
    grid = [[NORTH | EAST | SOUTH | WEST for _ in range(width)]
            for _ in range(height)]
    for x in range(width - 1):
        grid[0][x] &= ~EAST
        grid[0][x + 1] &= ~WEST
    for y in range(height - 1):
        grid[y][width - 1] &= ~SOUTH
        grid[y + 1][width - 1] &= ~NORTH
    return grid


def render_maze(grid: list[list[int]], entry=None, exit=None, path=None) -> str:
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
            top += "+" + ("---" if cell & NORTH else "   ")
            marker = " "
            if (x, y) in path:
                marker = "*"
            if (x, y) == entry:
                marker = "E"
            elif (x, y) == exit:
                marker = "X"
            middle += ("|" if cell & WEST else " ") + f" {marker} "
        lines.extend((top + "+", middle + ("|" if row[-1] & EAST else " ")))
    lines.append("+" + "---+" * len(grid[0]))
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
