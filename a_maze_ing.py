#!/usr/bin/env python3


from __future__ import annotations

import sys
from typing import TextIO

from pydantic import BaseModel, ConfigDict, Field, ValidationError
from pydantic import field_validator, model_validator


class Configuration(BaseModel):
    """Validated maze configuration."""

    model_config = ConfigDict(extra="forbid", frozen=True)

    width: int = Field(gt=0)
    height: int = Field(gt=0)
    entry: tuple[int, int]
    exit: tuple[int, int]
    output_file: str = Field(min_length=1)
    perfect: bool
    seed: int | str | None = None

    @field_validator("entry", "exit", mode="before")
    @classmethod
    def parse_coordinate(cls, value: object) -> object:
        """Parse coordinates supplied as configuration text."""
        if isinstance(value, str):
            return _coordinate(value, "coordinate")
        return value

    @field_validator("perfect", mode="before")
    @classmethod
    def parse_boolean(cls, value: object) -> object:
        """Accept only the boolean spellings required by the subject."""
        if isinstance(value, bool):
            return value
        if isinstance(value, str) and value.lower() in {"true", "false"}:
            return value.lower() == "true"
        raise ValueError("PERFECT must be True or False")

    @field_validator("seed", mode="before")
    @classmethod
    def parse_seed(cls, value: object) -> object:
        """Keep text seeds while converting numeric seeds to integers."""
        if isinstance(value, str):
            try:
                return int(value)
            except ValueError:
                return value
        return value

    @model_validator(mode="after")
    def validate_coordinates(self) -> "Configuration":
        """Check entry and exit after dimensions have been validated."""
        for name, (x, y) in (("ENTRY", self.entry), ("EXIT", self.exit)):
            if not (0 <= x < self.width and 0 <= y < self.height):
                raise ValueError(f"{name} is outside the maze")
        if self.entry == self.exit:
            raise ValueError("ENTRY and EXIT must be different")
        return self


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
        line = raw_line.strip()
        if not line or line.startswith("#"):
            continue
        if "=" not in line:
            raise ValueError(f"line {line_number}: expected KEY=VALUE")
        key, value = (part.strip() for part in line.split("=", 1))
        if not key or not value:
            raise ValueError(f"line {line_number}: key and value are required")
        if key.upper() in values:
            message = f"line {line_number}: duplicate key {key.upper()}"
            raise ValueError(message)
        values[key.upper()] = value
    try:
        data = {key.lower(): value for key, value in values.items()}
        return Configuration.model_validate(data)
    except ValidationError as error:
        raise ValueError(str(error)) from error


def display_grid(grid: list[list[int]], config: Configuration,
                 path: list[tuple[int, int]] | None = None) -> str:
    """Display a grid supplied by the maze generator."""
    from ui.terminal import render_maze

    screen = render_maze(grid, config.entry, config.exit, path)
    print(screen)
    return screen


def main() -> int:
    """Validate the single configuration argument."""
    if len(sys.argv) != 2:
        print("Usage: a_maze_ing.py config.txt", file=sys.stderr)
        return 1
    try:
        with open(sys.argv[1], encoding="utf-8") as config_file:
            parse_config(config_file)
    except (OSError, ValueError) as error:
        print(f"Error: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
