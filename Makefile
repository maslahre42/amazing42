PYTHON ?= python3
CONFIG ?= config.txt

.PHONY: run refresh test

run:
	$(PYTHON) a_maze_ing.py $(CONFIG)

refresh:
	$(PYTHON) a_maze_ing.py $(CONFIG) --refresh

test:
	$(PYTHON) -m unittest -v test_terminal.py
