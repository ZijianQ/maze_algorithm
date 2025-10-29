import pygame
from mazeModel import Player
from mazeController import MazeController
from mazeView import MazeView
from utils import generate_maze, dfs  # Import the maze generation methods

# Initialize Pygame
pygame.init()
screen = pygame.display.set_mode((800, 600))  # Set the window size as needed
pygame.display.set_caption("Maze Game")

# Generate the maze
maze_width = 20
maze_height = 20
maze, _ = generate_maze(maze_width, maze_height, dfs)  # Pass the DFS method as generator_method

# Create the player and controller
player = Player(start_pos=(1, 1))  # Example starting position
controller = MazeController(player=player, height=maze_height, method="DFS")  # Pass required arguments

# Main game loop
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            exit()

        # Handle input for player movement
        controller.handle_input(event, maze)

    # Render the maze and player
    screen.fill((255, 255, 255))
    MazeView.draw_maze(screen, maze)  # Draw the maze
    MazeView.draw_player(screen, player)  # Draw the player
    pygame.display.update()

