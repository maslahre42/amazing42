"""Small terminal helpers for displaying an existing maze grid."""

from collections.abc import Iterable

NORTH = 1
EAST = 2
SOUTH = 4
WEST = 8
RESET = "\033[0m"
GREEN = "\033[32m"
RED = "\033[31m"
YELLOW = "\033[33m"
BLUE = "\033[34m"
CYAN = "\033[36m"
MAGENTA = "\033[35m"

Coordinate = tuple[int, int]
Grid = list[list[int]]


def render_maze(grid: Grid, entry: Coordinate | None = None,
                exit: Coordinate | None = None,
                path: Iterable[Coordinate] | None = None,
                color: bool = True, wall_color: str = BLUE,
                path_color: str = YELLOW) -> str:
    """Render wall masks as a simple text maze.

    The generator owns the grid. This module only turns it into terminal text.
    """
    if not grid or not grid[0]:
        return ""
    path_cells = set(path or [])
    lines: list[str] = []
    for y, row in enumerate(grid):
        top = ""
        middle = ""
        for x, cell in enumerate(row):
            north = "---" if cell & NORTH else "   "
            west = "|" if cell & WEST else " "
            if color and cell & NORTH:
                north = f"{wall_color}{north}{RESET}"
            if color and cell & WEST:
                west = f"{wall_color}{west}{RESET}"
            top += "+" + north
            marker = " "
            if (x, y) in path_cells:
                marker = "*"
            if (x, y) == entry:
                marker = "E"
                if color:
                    marker = f"{GREEN}{marker}{RESET}"
            elif (x, y) == exit:
                marker = "X"
                if color:
                    marker = f"{RED}{marker}{RESET}"
            elif (x, y) in path_cells and color:
                marker = f"{path_color}{marker}{RESET}"
            middle += west + f" {marker} "
        east = "|" if row[-1] & EAST else " "
        if color and row[-1] & EAST:
            east = f"{wall_color}{east}{RESET}"
        lines.extend((top + "+", middle + east))
    bottom = ""
    for cell in grid[-1]:
        south = "---" if cell & SOUTH else "   "
        if color and cell & SOUTH:
            south = f"{wall_color}{south}{RESET}"
        bottom += "+" + south
    lines.append(bottom + "+")
    return "\n".join(lines)
