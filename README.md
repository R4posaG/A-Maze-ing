*This project has been created as part of the 42 curriculum by hde-albu, hjacinto.*

# A-Maze-ing

<img width="893" height="948" alt="image" src="https://github.com/user-attachments/assets/371511d0-ce37-44df-98b9-79ff620d96f4" />


## Description
**A-Maze-ing** is a procedural maze generator, pathfinding solver, and interactive terminal visualizer written in pure Python. Given a configuration file, the application builds either a perfect spanning-tree maze (`PERFECT=True`) or a braided, multi-path Pac-Man style arena (`PERFECT=False`) featuring an embedded `"42"` wall signature, finds the shortest route between entry and exit using Breadth-First Search (BFS), renders the maze in color using ANSI escape codes, and exports the grid and solution in hexadecimal format.

The core generation and pathfinding engine is decoupled into a standalone, reusable Python package (`mazegen`) that can be installed via `pip` and imported into future projects.

### Key Features
* **Pure Python Matrix Engine:** Uses native nested lists and bitwise wall flags (`North=1`, `East=2`, `South=4`, `West=8`) without heavy external array dependencies.
* **Multiple Generation Algorithms (Bonus):** Supports both **Iterative Depth-First Search (DFS)** and **Randomized Prim's Algorithm** via the `DFS` configuration flag.
* **Perfect & Imperfect Maze Modes (Bonus):** Supports both single-path spanning trees and braided Pac-Man layouts with zero dead-ends, open corners, an open center corridor, and no `3x3` open areas.
* **Adaptive `"42"` Logo Forcefield:** Automatically embeds a solid `"42"` signature in the center of the grid whenever dimensions meet the minimum threshold (`WIDTH >= 11` and `HEIGHT >= 9`), leaving at least a 2-cell corridor buffer around the borders.
* **Shortest Path Solver (BFS):** Computes the optimal route from `ENTRY` to `EXIT` and translates it into cardinal direction steps (`N`, `E`, `S`, `W`).
* **Interactive Terminal UI:** Renders a proportional `2x2` character-scaled maze with customizable ANSI colors and live controls to regenerate mazes, toggle shortest-path visibility, or save and exit cleanly.

---

## Instructions

### Prerequisites
* Python **3.10** or higher
* `pip` and `make`

### Installation & Execution
1. **Install dependencies and set up the virtual environment (`env_maze`):**
   ```bash
   make install
   ```
   *(Creates the `env_maze` virtual environment and installs the package along with `mypy`, `flake8`, and `build`.)*

2. **Run the main application:**
   ```bash
   make run
   ```
   *(Or run `make` / `make all` to install and execute in one step, or run directly via `env_maze/bin/python3 a_maze_ing.py config.txt`.)*

3. **Run in debug mode (`pdb`):**
   ```bash
   make debug
   ```

4. **Build the reusable package artifacts (`.whl` and `.tar.gz`):**
   ```bash
   make build
   ```
   *(Builds the distribution packages and places them directly in the repository root.)*

5. **Run static type checking and style linting:**
   ```bash
   make lint
   make lint-strict
   ```

6. **Clean temporary caches, build files, or the virtual environment:**
   ```bash
   make clean    # Removes __pycache__ and .mypy_cache
   make fclean   # Removes caches, *.egg-info, and env_maze
   make re       # Full clean rebuild and run
   ```

---

## Configuration File Format
The program reads a plain-text `KEY=VALUE` configuration file. Empty lines and lines starting with `#` are ignored, just like a comment in Python.

| Key | Required | Format / Type | Description |
| :--- | :--- | :--- | :--- |
| `WIDTH` | Yes | Integer (`4 <= WIDTH <= 40`) | Number of columns in the maze grid (capped at `40` in `config.txt` to fit 42 Lisbon cluster terminal screens cleanly). |
| `HEIGHT` | Yes | Integer (`4 <= HEIGHT <= 20`) | Number of rows in the maze grid (capped at `20` in `config.txt` to fit 42 Lisbon cluster terminal screens cleanly). |
| `ENTRY` | Yes | `x,y` integers | Starting coordinates (`0 <= x < WIDTH`, `0 <= y < HEIGHT`). Must not overlap `EXIT` or the `"42"` logo. |
| `EXIT` | Yes | `x,y` integers | Target coordinates (`0 <= x < WIDTH`, `0 <= y < HEIGHT`). Must not overlap `ENTRY` or the `"42"` logo. |
| `OUTPUT_FILE` | Yes | File path string | Destination file where the hexadecimal grid, coordinates, and shortest path are saved. |
| `PERFECT` | Yes | `True` or `False` | `True` generates a single-path perfect maze; `False` turns dead-ends into loops. |
| `SEED` | No | Non-negative integer | Optional random seed for deterministic, reproducible maze generation. |
| `DFS` | No | `True` or `False` | Optional algorithm selector (`True` uses Iterative DFS; `False` uses Randomized Prim's). Defaults to `True`. |

*(Note: The `40x20` upper size limit applies only to the CLI configuration parser for terminal rendering; the standalone `mazegen` package imposes no upper dimension limit.)*

### Example `config.txt`
```ini
# Maze dimensions
WIDTH=20
HEIGHT=15

# Start and end coordinates (x,y)
ENTRY=0,0
EXIT=19,14

# Output and generation settings
OUTPUT_FILE=maze.txt
PERFECT=True

# Optional
SEED=42
DFS=False
```

---

## Maze Generation Algorithm

The generator supports two distinct spanning-tree algorithms (`Iterative DFS` and `Randomized Prim's`), both operating on a 2D bitmask matrix where each cell starts with all four walls closed (`15`, or `0b1111` in binary: `North=1`, `East=2`, `South=4`, `West=8`).

### 1. Iterative Depth-First Search (Recursive Backtracker)
Used as the default carving algorithm (`DFS=True`), implemented iteratively with an explicit LIFO stack (`step_list`) to avoid Python recursion limits on large grids:
* Starting from `(0, 0)`, the carver picks a random unvisited cardinal neighbor via `Compass.move_cell()`, clears the shared wall bits using bitwise AND + NOT (`&= ~direction`), and pushes the neighbor onto the stack.
* When a cell has no unvisited neighbors, it pops from the stack until a cell with unexplored branches is found.
* **Characteristics:** Fast ($O(W \times H)$ time and space) and produces long, winding corridors with balanced dead-ends.

### 2. Randomized Prim's Algorithm (Bonus)
Implemented as a second generation option (`DFS=False`) using a dynamic frontier list (`explorer_lst`):
* Starting from `(0, 0)`, the algorithm randomly selects any active frontier cell (`random.choice(explorer_lst)`) rather than always extending the most recently visited cell.
* If the chosen cell has unvisited neighbors, one is selected at random, the wall between them is removed, the neighbor is marked visited immediately to prevent duplicate carving, and it is added to `explorer_lst`. Once a cell has no remaining unvisited neighbors, it is removed from `explorer_lst`.
* **Characteristics:** Grows outward radially in all directions simultaneously, creating shorter branches and more frequent intersections than DFS.

### 3. Post-Processing Braiding (`PERFECT=False` — Bonus)
To generate Pac-Man style looping mazes with zero dead-ends and no illegal `3x3` open areas:
1. A full spanning tree is carved first (via DFS or Prim's) to guarantee global connectivity.
2. The four corner cells are opened inward, and the vertical center corridor between the `"4"` and `"2"` is opened through to the main grid on both ends.
3. A post-processing pass scans for dead-end cells (cells with exactly 3 closed walls) and removes one valid internal wall that does not border the outer map edges or any solid `"42"` logo block (`maze_matrix[r][c] == 15`). Because only 3-wall dead-ends are converted into 2-wall pass-through corridors, wide `3x3` open courtyards are prevented.

### 4. Shortest Path Solver (BFS)
Shortest-path discovery is implemented using **Breadth-First Search (BFS)** rather than Depth-First Search. While DFS works well for generating winding mazes, it can find suboptimal routes when multiple paths exist (such as in `PERFECT=False` braided mazes):
* **Concentric Wavefront Exploration (FIFO Queue):** Starting from `ENTRY`, valid unvisited neighbors are pushed into a FIFO queue (`explore_list`). Expanding layer-by-layer guarantees nodes are reached in shortest-distance order.
* **Visited Guard & Breadcrumb Mapping:** Each visited cell is marked immediately and recorded in `move_dict` as `(next_row, next_col): (row, col)`.
* **Path Reconstruction:** Once `EXIT` is reached, `move_dict` is traced backward to `ENTRY`, reversed, and translated into cardinal direction letters (`N`, `E`, `S`, `W`) during file export.

---

## Reusable Module (`mazegen`)
The core maze engine is packaged as **`mazegen`** and distributed at the root of this repository (`mazegen-1.0.0-py3-none-any.whl` and `mazegen-1.0.0.tar.gz`) under the **MIT License** (see `LICENSE.md`), allowing unrestricted reuse and distribution in future projects.

### Installation
```bash
pip install mazegen-1.0.0-py3-none-any.whl
```

### Usage Example
```python
from mazegen import MazeGenerator

# Instantiate with required parameters (defaults to seed=None and dfs=True)
generator = MazeGenerator(
    width=20,
    height=15,
    perfect=True,
    entry=(0, 0),
    exit=(19, 14),
)

# Optional parameters: pass seed for reproducibility and/or dfs=False for Randomized Prim's
custom_generator = MazeGenerator(
    width=20,
    height=15,
    perfect=False,
    entry=(0, 0),
    exit=(19, 14),
    seed=42,
    dfs=False,
)

# Generate the maze grid and compute the shortest path
generator.generate_maze()
generator.solve_maze()

# Access the generated bitmask grid (0-15), shortest path, and "42" logo coordinates
grid = generator.matrix
solution_path = generator.path
logo_coords = generator.logo

# Export the hexadecimal maze and shortest path to a file
generator.save_maze("<file_name>.txt")
```

---

## Team & Project Management

### Roles
* **`hde-albu`:** Core generation algorithms (Iterative DFS, Randomized Prim's, Pac-Man braiding), BFS solver, ANSI terminal renderer, optional `SEED`/`DFS` flags, and standalone `mazegen` packaging.
* **`hjacinto`:** Full configuration parsing and validation, `Makefile`, output serialization, early terminal hexadecimal rendering prototypes, code refactoring into clean modular functions, and testing/linting.

### Planning & Retrospective
* **Anticipated Planning vs. Actual Evolution:** We started without a formal upfront roadmap—both jumping straight into building maze carving algorithms independently so we would both learn the underlying logic firsthand. Early on, `hde-albu` explored building a graphical interface with MiniLibX (`mlx`) before pivoting back to the terminal, where `hjacinto` had already prototyped hexadecimal grid output. From there, `hde-albu` built out the main application files, carving/solving algorithms (later adding `SEED` and the `DFS`/Prim's toggle), and packaged `mazegen`, while `hjacinto` took over configuration parsing/validation and refactored the code into clean, separate functions. We mostly worked asynchronously and met up at school to sync and share progress.
* **What worked well:** Both teammates building the carving logic early ensured we both mastered the core algorithm; asynchronous experimentation let us explore `mlx` vs. terminal rendering quickly, and in-person campus syncs helped align interfaces and refactor the codebase into clean, modular functions.
* **What could be improved:** Defining clear module boundaries and data interfaces earlier would have made merging our components into the final `mazegen` package smoother from the start.
* **Tools Used:** Python 3.10+, `setuptools` / `build`, `mypy --strict`, `flake8`, `make`, Git, VS Code.

---

## Resources
* **Python Reference & Tutorials:** [W3Schools — Python Tutorial](https://w3schools.com) (used for reviewing Python syntax, built-in data structures, file handling, and string formatting).
* **Community Q&A:** [Stack Overflow](https://stackoverflow.com) (used for troubleshooting specific Python behaviors, relative imports, and packaging questions).
* **Maze Generation Algorithms:** [Jamis Buck — Maze Generation: Recursive Backtracking](https://jamisbuck.org) (used to study the Recursive Backtracker spanning-tree algorithm).
* **ANSI Escape Sequences:** [ANSI Escape Code Reference](https://wikipedia.org)
* **Use of AI:** AI assistance was used strictly as an architectural sounding board and debugging guide (explaining BFS queue theory, bitwise masking concepts, `pyproject.toml` structure, and reviewing edge cases) without generating code solutions.

## Screenshots

<img width="332" height="415" alt="image" src="https://github.com/user-attachments/assets/ec687992-67d5-4965-914b-f34db97eda3a" />

<img width="612" height="587" alt="image" src="https://github.com/user-attachments/assets/8ef8fb80-b284-4032-a928-408b6002c963" />

<img width="1061" height="942" alt="image" src="https://github.com/user-attachments/assets/944522fd-3b91-4b00-b66e-5ffe2781775a" />


<img width="1173" height="971" alt="image" src="https://github.com/user-attachments/assets/bc41b658-55c7-4e4c-814a-213b80e27e97" />
