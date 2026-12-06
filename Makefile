VENV         := env_maze
PIP          := $(VENV)/bin/pip
PYTHON       := $(VENV)/bin/python3


all: install run


install:
	@python3 -m venv $(VENV)
	@$(PIP) install --upgrade pip
	@$(PIP) install ".[a_mazing_dep]"
	@rm -rf build
	@rm -rf mazegen.egg-info

run:
	@$(PYTHON) a_maze_ing.py config.txt || true


debug: install
	@$(PYTHON) -m pdb a_maze_ing.py config.txt || true


build:
	@$(PYTHON) -m build
	@mv dist/mazegen* .
	@rm -rf dist
	@rm -rf mazegen.egg-info


clean:
	@rm -rf .mypy_cache
	@rm -rf __pycache__
	@rm -rf */__pycache__


lint: clean
	$(PYTHON) -m flake8 --exclude=$(VENV) .
	$(PYTHON) -m mypy . --warn-return-any --warn-unused-ignores --ignore-missing-imports --disallow-untyped-defs --check-untyped-defs


lint-strict: clean
	$(PYTHON) -m flake8 --exclude=$(VENV) .
	$(PYTHON) -m mypy . --strict


fclean: clean
	@rm -rf $(VENV)
	@rm -rf *.egg-info


re: fclean all


.PHONY: install run debug build clean lint lint-strict fclean