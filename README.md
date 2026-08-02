*This project is part of the 42 curriculum and is developed by malshare and padhikar.*

<!-- A “Description” section that clearly presents the project, including its goal and a brief overview. -->
<!-- An “Instructions” section containing any relevant information about compilation, installation, and/or execution. -->
<!-- A “Resources” section listing classic references related to the topic (documentation, articles, tutorials, etc.), as well as a description of how AI was used specifying for which tasks and which parts of the project. -->
<!-- Additional sections may be required depending on the project (e.g., usage examples, feature list, technical choices, etc.) -->
# A-Maze-ing !!!

---

# Authors

## malshare (Mhd Zakaria Alsharef)

### Contributions
- Implement maze generator class using Prim's algorithm. Handle seed constraints `42` and non-perfect maze structure modifications.
- Implement path generator class using A* algorithm after scaning the matrix from `ENTRY` to `EXIT` coordinates, gicing the track sequence (`N, E, S, W`)
- 

## padhikar (Pratik Adhikari)

### Contributions
- Initialisation (Configuration load/parser) + Hexadecimal Matrix Evaluator to create output
- Front-End UI : Design rendering logic using MiniLibX (MLX) {Animation on maze generation}
- Configure build systems (`Makefile`, `pyproject.toml`) to compile standalone `.whl` file

---

## Project Goal

---

# Strategies

---

## Main Flow

The program starts in `a_maze_ing.py`.

The current flow is:

1. Parse the config.txt and create config dictionary
    - Convert to dictionary; 
    - Check for all the flags and values to be as per requirement/valid.

2. Config dictionary to be used by Prim's algorithm to create the hexadecimal map

3. hexadecimal maze map being loaded into the UI
4. 

If there is no input, the program exits without printing anything.

If input is invalid, the program prints:

```text
Error
```

to standard error.

## Files Described Here
<!-- 
```text
Files implemented (present in repository):

	push_swap.c              - program entry point and stack node creation
	push_swap.h              - shared structs, enums, and function prototypes
	push_options.c           - option parsing and config initialization
	push_parse_helper.c      - argument parsing, duplicate checks, and number checks
	push_utils_function.c    - parsing helpers and stack insertion helpers
	push_helper_free.c       - memory cleanup helpers
	push_disorder.c          - disorder score calculation for adaptive selection
	push_index.c             - coordinate compression / index mapping
	algorithm_adaptive.c     - adaptive strategy dispatcher
	algorithm_simple.c       - simple (O(n^2)) strategy
	algorithm_medium.c       - medium (chunk-based) strategy
	algorithm_complex.c      - complex (radix / window) strategy
	push_stack_utils.c       - stack helpers (size, positions, is_sorted)
	operation_push.c         - pa / pb
	operation_rotate.c       - ra / rb / rr
	operation_reverse.c      - rra / rrb / rrr
	operation_swap.c         - sa / sb / ss
	print_benchmark.c        - benchmark output to stderr
	ft_split.c               - local string split helper
	ft_printf.c              - local printf implementation
	ft_printf_helper_fun.c   - printf helper functions
	Makefile                 - build, clean, bonus and test rules
	checker_bonus.c          - bonus checker (if present / built)

``` -->

## Build

## Usage


## Combined Commands


## Benchmark Mode
<!-- 
Benchmark mode is enabled with:

```sh
--bench
```

Benchmark output is printed to standard error, while sorting instructions remain
on standard output.

This keeps the program compatible with a checker:

```sh
./push_swap --bench --adaptive 4 67 3 87 23 2> bench.txt | ./checker_linux 4 67 3 87 23
cat bench.txt
```

Example benchmark output:

```text
[bench] disorder: 40.00%
[bench] strategy: Adaptive / O(n sqrt(n))
[bench] total_ops: 9
[bench] sa: 0  sb: 0  ss: 0  pa: 2  pb: 2
[bench] ra: 4  rb: 0  rr: 0  rra: 1  rrb: 0  rrr: 0
```

The benchmark tracks:

- disorder percentage;
- selected strategy;
- total operation count;
- count for each operation. -->

---

# Bonus Checker
<!-- 
Build:

```bash
make bonus
```

Usage:

```bash
ARG="4 2 3 1"

./push_swap $ARG | ./checker $ARG
```

Expected result:

```text
OK
```

The checker:

- Reads operations from stdin.
- Executes them on the provided stacks.
- Prints OK if sorted.
- Prints KO otherwise.
- Prints Error on invalid input or instructions. -->

---
## Testing
<!-- 
Run:

```sh
make
make test
```

Manual parser checks:

```sh
./push_swap 3 2 1
./push_swap "3 2 1"
./push_swap 1 two 3
./push_swap "" 1
./push_swap 123abc
./push_swap 1 2 2
./push_swap 2147483648
./push_swap -2147483649
```

Manual benchmark check:

```sh
./push_swap --bench --medium 10 1 9 2 8 3 7 4 6 5 2> bench.txt
cat bench.txt
```

Manual complex strategy operation count check:

```sh
shuf -i 0-9999 -n 500 > args.txt
./push_swap --complex $(cat args.txt) | wc -l
``` -->

## Before Committing
<!-- 
Run:

```sh
make fclean
make
make test
make clean
```

Check:

- no debug printing remains in normal output;
- normal output contains only valid push_swap instructions;
- invalid input prints exactly one `Error`;
- benchmark output goes to standard error;
- `.o` files and the compiled binary are not committed;
- files remain 42 Norm friendly. -->

## Team Workflow
<!-- 
Use separate branches for teammate work.

Update from the stable branch:

```sh
git checkout master
git pull
```

Create or switch to your branch:

```sh
git checkout -b your-branch
```

Commit your work:

```sh
git add .
git commit -m "Describe the change"
```

Push your branch:

```sh
git push -u origin your-branch
```

When merging teammate work, check status first:

```sh
git status
git branch
```

After merging, rebuild and test before pushing.

## Current Notes

- Benchmark mode is available and writes metrics to standard error.
- Adaptive mode is available and chooses a strategy from the disorder score.
- Complex strategy uses binary radix sort on normalized indexes.
- Keep README updates aligned with the parts each teammate owns. -->

## Resources

References used:
<!-- 
-   [Radix sort](https://www.geeksforgeeks.org/dsa/radix-sort/) was used as complex algorithm for n(log(n)) moves. 
- Coordinate compression techniques
- Stack-based sorting algorithms
- Big-O complexity analysis

Useful references:

- [Visualisation](https://codepen.io/ahkoh/full/bGWxmVz)
- https://en.wikipedia.org/wiki/Radix_sort
- https://en.wikipedia.org/wiki/Sorting_algorithm
- https://en.wikipedia.org/wiki/Big_O_notation -->

---

# AI Usage Disclosure

Artificial intelligence tools were used as development assistants for:
<!-- 
- Documentation drafting
- README structure
- Code review suggestions
- Test generation ideas
- Testing the code and debug it
- Getting some suggestion on hard algorithms to understand the logic of that like bits by bits checking

All design decisions, implementation, debugging, and final validation were performed manually by the project contributors. -->