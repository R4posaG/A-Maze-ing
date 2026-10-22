VENV         := maze_env
VENV_BIN     := $(VENV)/bin
PIP          := $(VENV_BIN)/pip
PYTHON       := $(VENV_BIN)/python3


all: install


install:
	@python3 -m venv $(VENV)
	@$(PIP) install --upgrade pip
	@$(PIP) install -r config/requirements.txt


run:
	@$(PYTHON) a_maze_ing.py */config.txt || true


debug:
	@$(PYTHON) -pdb a_maze_ing.py */config.txt || true


clean:
	@rm -rf */__pycache__
	@rm -rf .mypy_cache
	@echo "Cleaned."


lint:
	$(PYTHON) -m flake8 .
	$(PYTHON) -m mypy . --warn-return-any --warn-unused-ignores --ignore-missing-imports --disallow-untyped-defs --check-untyped-defs


lint-strict:
	$(PYTHON) -m flake8 .
	$(PYTHON) -m mypy . --strict


fclean: clean
	@rm -rf $(VENV)


re: fclean all


.PHONY: install run debug build clean lint lint-strict fclean