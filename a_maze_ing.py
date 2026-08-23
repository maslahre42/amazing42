#!/usr/bin/env python3


from __future__ import annotations

from dataclasses import dataclass
import sys
from typing import TextIO


@dataclass(frozen=True)
class Configuration:
    """Validated maze configuration."""

    width: int
    height: int
    entry: tuple[int, int]
    exit: tuple[int, int]
    output_file: str
    perfect: bool
    seed: int | str | None = None


def _coordinate(value: str, key: str) -> tuple[int, int]:
    """Parse a coordinate value."""
    parts = [part.strip() for part in value.split(",")]
    if len(parts) != 2:
        raise ValueError(f"{key} must have the form x,y")
    try:
        return int(parts[0]), int(parts[1])
    except ValueError as error:
        raise ValueError(f"{key} coordinates must be integers") from error


def parse_config(stream: TextIO) -> Configuration:
    """Parse and validate KEY=VALUE configuration lines."""
    values: dict[str, str] = {}
    for line_number, raw_line in enumerate(stream, 1):
        # print(f"#{line_number} is {raw_line}")
        line = raw_line.strip()
        if not line or line.startswith("#"):
            continue
        if "=" not in line:
            raise ValueError(f"line {line_number}: expected KEY=VALUE")
        key, value = (part.strip() for part in line.split("=", 1))
        if not key or not value:
            raise ValueError(f"line {line_number}: key and value are required")
        values[key.upper()] = value
    required = {"WIDTH", "HEIGHT", "ENTRY", "EXIT", "OUTPUT_FILE", "PERFECT"}
    missing = required - values.keys()
    if missing:
        raise ValueError(f"missing {', '.join(sorted(missing))} keys")
    try:
        width = int(values["WIDTH"])
        height = int(values["HEIGHT"])
    except ValueError as error:
        raise ValueError("WIDTH and HEIGHT must be integers") from error
    perfect_value = values["PERFECT"].lower()
    if perfect_value not in {"true", "false"}:
        raise ValueError("PERFECT must be True or False")
    seed: int | str | None = values.get("SEED")
    if seed is not None:
        try:
            seed = int(seed)
        except ValueError:
            pass
    entry = _coordinate(values["ENTRY"], "ENTRY")
    exit = _coordinate(values["EXIT"], "EXIT")
    for name, coordinate in (("ENTRY", entry), ("EXIT", exit)):
        x, y = coordinate
        if not (0 <= x < width and 0 <= y < height):
            raise ValueError(f"{name} is outside the maze")
    return Configuration(
        width=width,
        height=height,
        entry=entry,
        exit=exit,
        output_file=values["OUTPUT_FILE"],
        perfect=perfect_value == "true",
        seed=seed,
    )


def display_grid(grid: list[list[int]], config: Configuration,
                 path=None, solution="") -> str:
    """Display and save a grid supplied by the maze generator."""
    from ui.terminal import format_output, render_maze

    screen = render_maze(grid, config.entry, config.exit, path)
    print(screen)
    with open(config.output_file, "w", encoding="utf-8") as output:
        output.write(format_output(grid, config.entry, config.exit, solution))
    return screen


def main():
    if len(sys.argv) == 3 and sys.argv[1] == "--visualize":
        try:
            from ui.terminal import read_output, render_maze, solution_path
            grid, entry, exit, solution = read_output(sys.argv[2])
            print(render_maze(grid, entry, exit, solution_path(entry, solution)))
        except (OSError, ValueError, StopIteration, IndexError):
            print("Error", file=sys.stderr)
        return
    if len(sys.argv) not in {2, 3} or (len(sys.argv) == 3 and sys.argv[2] != "--refresh"):
        print("Usage: a_maze_ing.py config.txt [--refresh]")
        return
    arguments = sys.argv[1]
    try:
        with open(arguments) as config_file:
            config = parse_config(config_file)
    except (OSError, ValueError):
        print("Error", file=sys.stderr)
        return
    from ui.terminal import demo_grid, run_refresh

    grid = demo_grid(config.width, config.height)
    display_grid(grid, config, [config.entry, config.exit])
    if len(sys.argv) == 3:
        print("Press Enter for a preview refresh, or q then Enter to quit.")
        run_refresh(lambda: demo_grid(config.width, config.height),
                    config.entry, config.exit)


if __name__ == "__main__":
    main()
