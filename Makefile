PYTHON ?= python3
CONFIG ?= config.txt

.PHONY: run refresh visualize test

run:
	$(PYTHON) a_maze_ing.py $(CONFIG)

refresh:
	$(PYTHON) a_maze_ing.py $(CONFIG) --refresh

visualize:
	$(PYTHON) a_maze_ing.py --visualize $(FILE)

test:
	$(PYTHON) -m unittest -v test_terminal.py
