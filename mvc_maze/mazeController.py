import pygame
from mazeModel import MazeModel
from mazeView import MazeView

class MazeController:
    def __init__(self, player, height, method):
        self.player = player
        self.height = height
        self.method = method
        self.model = MazeModel(height)  # Assuming MazeModel uses height in its initialization
        self.view = MazeView()  # Assuming MazeView handles rendering

    def handle_input(self, event, maze):
        """Update the player's position based on keypress."""
        x, y = self.player.position
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_UP:
                new_position = (x - 1, y)
            elif event.key == pygame.K_DOWN:
                new_position = (x + 1, y)
            elif event.key == pygame.K_LEFT:
                new_position = (x, y - 1)
            elif event.key == pygame.K_RIGHT:
                new_position = (x, y + 1)
            else:
                return  # No action for other keys

            self.player.move(maze, new_position)

    def create_and_display_maze(self):
        """Generate and display the maze."""
        self.model.initialize_maze()
        self.model.generate_maze(self.method)  # Assuming generate_maze takes 'method' as an argument
        self.view.display_gui(self.model.matrix_0_1)  # Display the maze with GUI
