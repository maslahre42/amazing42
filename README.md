# A-Maze-ing !!!

*This project has been created as part of the 42 curriculum by **malshare** and **padhikar**.*

---

# Authors

## malshare (Mhd Zakarea Alshareef)

### Contributions

- **Maze Generation Engine (`mazegen/generator.py`)**
  - Implemented a randomized maze generator using **Prim's Algorithm**.
  - Added deterministic generation through seed support.
  - Prevented unwanted `3×3` open spaces in imperfect mazes.
  - Implemented optional perfect/imperfect maze generation.

- **Path Solver (`mazegen/solver.py`)**
  - Implemented an **A\*** pathfinding algorithm.
  - Computes the shortest path from `ENTRY` to `EXIT`.
  - Produces the direction sequence using:
    ```
    N, E, S, W
    ```

- **42 Mask Integration**
  - Added the internal `"42"` obstacle pattern inside generated mazes.
  - Includes boundary validation for maps that are too small.

---

## padhikar (Pratik Adhikari)

### Contributions

- **Configuration & Parsing (`a_maze_ing.py`)**
  - Implemented configuration parser using `KEY=VALUE` format.
  - Added exception-safe validation.
  - Converts generated mazes into hexadecimal wall matrices.

- **Graphical Interface (`ui/graphical.py`)**
  - Designed the interactive frontend using **MiniLibX (MLX)**.
  - Added:
    - Color palette switching
    - Path visibility toggle
    - Generation animation

- **Project Infrastructure**
  - Created project build system.
  - Managed:
    - `.gitignore`
    - `Makefile`
    - `pyproject.toml`
  - Configured wheel package generation.

---

# Project Goal

The objective of **A-Maze-ing** is to build a robust maze generator and visualizer in **Python 3.10+**.

The application:

- Reads maze parameters from a configuration file.
- Generates random mazes using graph algorithms.
- Solves the maze using **A\***.
- Displays the maze through an interactive graphical interface.
- Produces reusable package builds.

---

# Strategy

## 1. Hexadecimal Matrix Representation

Each maze cell is stored as a 4-bit wall mask.

| Bit | Value | Wall |
|-----|------|------|
| 0 | 1 | North |
| 1 | 2 | East |
| 2 | 4 | South |
| 3 | 8 | West |

A wall exists whenever its corresponding bit is set.

Adjacent cells always share matching walls.

---

## 2. Algorithms

### Maze Generation

Uses **Prim's Algorithm**.

- `PERFECT=True`
  - Produces exactly one valid path between any two cells.

- `PERFECT=False`
  - Removes additional walls while preventing oversized open spaces.

### Maze Solving

Uses the **A\*** search algorithm.

Outputs the shortest path as:

```
N E S W
```

---

# Program Flow

The application begins execution from:

```
a_maze_ing.py
```

Execution proceeds as follows.

## 1. Parse Configuration

- Read `KEY=VALUE` pairs.
- Ignore comments beginning with `#`.
- Validate:
  - WIDTH
  - HEIGHT
  - ENTRY
  - EXIT
  - OUTPUT_FILE
  - PERFECT

---

## 2. Generate Maze

Initialize:

```python
MazeGenerator(width, height, seed)
```

Then:

- Generate maze
- Apply Prim's algorithm
- Insert optional `"42"` mask

---

## 3. Solve Maze

Run **A\*** to compute the shortest path.

Produces:

```
ENTRY
 ↓
...
 ↓
EXIT
```

---

## 4. Export Output

Generate:

- Hexadecimal wall matrix
- Entry position
- Exit position
- Solution directions

---

## 5. Terminal Helpers

The terminal layer lives in `ui/terminal.py` and works with a grid supplied by
the maze generator. It does not generate or solve the maze itself.

```python
from ui.terminal import render_maze

screen = render_maze(grid, entry, exit, path)
```

Use `refresh_once` or `run_refresh` for ANSI clear-and-redraw simulation.
Enter requests another screen and `q` exits the refresh loop.

`format_output` and `write_output` produce hexadecimal wall rows followed by
entry, exit, and solution values in the configured output file.

---

# CLI Error Handling

If no configuration file is supplied:

```
Error
```

If parsing or validation fails:

```
Error
```

The message is printed to **stderr**.

---

# Project Structure

```text
a_maze_ing.py
config.txt
output_validator.py

ui/
└── terminal.py

mazegen/
│── __init__.py
│── generator.py
└── solver.py

ui/
│── __init__.py
└── graphical.py
```

---

# Build

Install dependencies:

```bash
make install
```

Run static analysis:

```bash
make lint
```

---

# Usage

Using Make:

```bash
make run CONFIG=config.txt
```

Or directly:

```bash
python3 a_maze_ing.py config.txt
```

---

# Combined Command

```bash
make clean && make lint && python3 a_maze_ing.py config.txt
```

---

# Testing

## Parser Tests

Missing file:

```bash
python3 a_maze_ing.py non_existent_file.txt
```

Invalid configuration:

```bash
python3 a_maze_ing.py corrupted_bounds.txt
```

---

## Maze Validation

```bash
python3 output_validator.py maze.txt
```

---

# Before Committing

Each contributor should verify:

- `make clean`
- `make lint`
- Full type hints (`mypy`)
- PEP 257 compliant docstrings
- No debug output
- No generated artifacts committed
- `.whl` files ignored
- `__pycache__` ignored

---

# Team Workflow

```bash
git checkout master
git pull

git checkout -b <intraname>

git add .
git commit -m "TYPE: Describe your changes"

git push -u origin <intraname>

git checkout main

# Update main with the latest remote changes
git pull origin main

# Merge your feature branch
git merge feature/your-feature-name

# Push the updated main branch
git push origin main
```

---

# Resources

### Graph Theory

- Prim's Algorithm
- Kruskal's Algorithm
- Depth-First Search

### Pathfinding

- A*
- Dijkstra
- Breadth-First Search

### Python Packaging

- `pyproject.toml`
- Wheel distributions
- pip packaging

---

# AI Usage Disclosure

Artificial intelligence tools were used during the initial planning phase to assist with:

- README structure
- Project organization

All core algorithms, implementation, testing, graphical interface, packaging, and validation logic are designed and implemented manually by the project contributors.

---
