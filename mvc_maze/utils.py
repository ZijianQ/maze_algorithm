from random import shuffle
import matplotlib.pyplot as plt
from collections import deque
import unionfind as uf



def initial_maze(width, height):
    """
    Generate an initial maze layout with walls (0) and paths (1).

    Parameters:
    - width (int): Number of cells horizontally.
    - height (int): Number of cells vertically.

    Returns:
    - list of lists: A 2D matrix representing the initial maze.
    """
    matrix_0_1 = [[0 for _ in range(2 * width + 1)] for _ in range(2 * height + 1)]
    for i in range(2 * height + 1):
        for j in range(2 * width + 1):
            if i % 2 == 0 or j % 2 == 0:
                matrix_0_1[i][j] = 0  # Wall
            else:
                matrix_0_1[i][j] = 1  # Path
    return matrix_0_1

def generate_maze(width, height, generator_method):
    """
    Generate a maze using a specified generation method.

    Parameters:
    - width (int): Maze width in cells.
    - height (int): Maze height in cells.
    - generator_method (function): A function to generate the maze (e.g., dfs, bfs, kruskal).

    Returns:
    - tuple:
        - list of lists: Final maze grid.
        - list: Generation process steps.
    """
    if not callable(generator_method):
        raise ValueError("Invalid generator method. Must be a callable function.")

    matrix_0_1 = initial_maze(width, height)
    starting_point = (1, 1)

    # Generate the maze and return the process
    _, process = generator_method(starting_point, matrix_0_1, None)
    return matrix_0_1, process

def dfs(starting_point, matrix_0_1, visited=None):
    """
    Depth-First Search (DFS) maze generation.

    Parameters:
    - starting_point (tuple): Starting cell (x, y).
    - matrix_0_1 (list of lists): Maze grid.
    - visited (set, optional): Set of visited cells.

    Returns:
    - tuple:
        - list of lists: Modified maze grid.
        - list: Process steps (visited cells and walls knocked down).
    """
    stack = [starting_point]
    visited = visited or set()
    visited.add(starting_point)
    directions = [(0, 2), (0, -2), (2, 0), (-2, 0)]  # Right, Left, Down, Up
    process = []

    while stack:
        current = stack.pop()
        x, y = current

        shuffle(directions)
        for dx, dy in directions:
            nx, ny = x + dx, y + dy
            if 0 <= nx < len(matrix_0_1) and 0 <= ny < len(matrix_0_1[0]) and (nx, ny) not in visited:
                visited.add((nx, ny))
                # Knock down the wall between cells
                if dx == 0:
                    matrix_0_1[x][(y + ny) // 2] = 1
                elif dy == 0:
                    matrix_0_1[(x + nx) // 2][y] = 1
                stack.append((nx, ny))
                process.append({'visited': (nx, ny), 'knocked_wall': ((x + nx) // 2, (y + ny) // 2)})
    return matrix_0_1, process

# BFS and Kruskal's method remain the same, for brevity.

def plot_maze(matrix_0_1, step=None, path=None):
    """
    Visualize the maze with optional search steps and solution path.

    Parameters:
    - matrix_0_1 (list of lists): Maze grid.
    - step (tuple, optional): Highlight a specific cell.
    - path (list of tuples, optional): Solution path.

    Returns:
    - matplotlib.figure.Figure: A plotted figure of the maze.
    """
    fig, ax = plt.subplots(figsize=(6, 6))
    ax.imshow(matrix_0_1, cmap='binary')  # Binary color map (black and white)
    if step:
        ax.scatter(step[1], step[0], color='yellow', s=50, label="Search Progress")
    if path:
        path_x, path_y = zip(*path)
        ax.plot(path_y, path_x, color='red', linewidth=2, label="Solution Path")
    ax.set_xticks([])
    ax.set_yticks([])
    return fig
