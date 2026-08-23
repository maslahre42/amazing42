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
