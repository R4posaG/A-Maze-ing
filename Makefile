
install:
	pip install -r config/requirements.txt


run:
	@python3 a_maze_ing.py /config/config.txt || true


debug:
	python3 -pdb maze.py


clean:
	@rm -rf */__pycache__
	@echo "Cleaned."


lint:
	python3 -m flake8
	python3 -m mypy . --warn-return-any --warn-unused-ignores --ignore-missing-imports --disallow-untyped-defs --check-untyped-defs


lint-strict:
	python3 -m mypy . --strict


.PHONY: run clean