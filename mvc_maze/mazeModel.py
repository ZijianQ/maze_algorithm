class Player:
    def __init__(self, start_pos):
        self.position = start_pos
        self.direction = None

    def move(self, maze, new_position):
        """Update player position if the move is valid."""
        x, y = new_position
        if 0 <= x < len(maze) and 0 <= y < len(maze[0]) and maze[x][y] == 0:
            self.position = new_position


class MazeModel:
    def __init__(self, height):
        self.height = height
        self.matrix_0_1 = []  # Initialize empty maze grid
        self.list_of_matrix = []  # For tracking maze generation steps

    def initialize_maze(self):
        """Initialize the maze with default walls and paths."""
        self.matrix_0_1 = [[0 for _ in range(2 * self.height + 1)] for _ in range(2 * self.height + 1)]

    def generate_maze(self, method):
        """Generate the maze using the specified method."""
        _, self.list_of_matrix = method((1, 1), self.matrix_0_1, None)
