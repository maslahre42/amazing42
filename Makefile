POETRY ?= poetry
PYTHON = $(POETRY) run python
CONFIG ?= config.txt

.PHONY: install run debug clean lint

install:
	$(POETRY) install --no-root

run:
	$(PYTHON) a_maze_ing.py $(CONFIG)

debug:
	$(PYTHON) -m pdb a_maze_ing.py $(CONFIG)

clean:
	find . -type f -name '*.pyc' -delete
	find . -type d -name '__pycache__' -empty -delete
	rm -rf .mypy_cache .pytest_cache build dist *.egg-info

lint:
	$(POETRY) run flake8 a_maze_ing.py ui
	$(POETRY) run mypy a_maze_ing.py ui/terminal.py
