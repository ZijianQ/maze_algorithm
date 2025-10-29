import pygame

class MazeView:
    @staticmethod
    def draw_maze(screen, maze):
        """Draw the maze on the screen."""
        cell_size = 20  # Adjust size as needed
        for y, row in enumerate(maze):
            for x, cell in enumerate(row):
                color = (0, 0, 0) if cell == 0 else (255, 255, 255)  # Wall: black, Path: white
                pygame.draw.rect(screen, color, (x * cell_size, y * cell_size, cell_size, cell_size))

    @staticmethod
    def draw_player(screen, player):
        """Draw the player on the screen."""
        x, y = player.position
        pygame.draw.rect(screen, (0, 0, 255), (y * 20, x * 20, 20, 20))

    def display_gui(self, maze):
        """Display the maze in a GUI (placeholder for future implementation)."""
        pass  # Add GUI implementation here if needed
