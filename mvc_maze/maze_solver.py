from collections import deque
import heapq
import math
from random import shuffle

def bfs_solver(maze, start, end):
    """
    Solves a maze using Breadth-First Search (BFS) to find the shortest path from start to end.

    Parameters:
    - maze (list of lists): 2D grid representing the maze, where 1 is a road and 0 is a wall.
    - start (tuple): Starting coordinates (x, y) in the maze.
    - end (tuple): Ending coordinates (x, y) in the maze.

    Returns:
    - path (list): List of tuples representing the shortest path from start to end, or None if no path exists.
    - visited (int): Count of visited node.
    - process (list): List of tuples representing the searching process in order.
    """

    # Initialize the queue for BFS with the start position
    queue = deque([start])
    # Set to track visited nodes and avoid revisiting
    visited = set()
    # Dictionary to map each node to its previous node, building a path
    bfs_path = {}

    # List to track the searching process
    process = []

    directions = [(0, 1), (-1, 0), (0, -1), (1, 0)] # East, South, West, North
    # BFS loop
    while queue:
        cur_x, cur_y = queue.popleft()
        if (cur_x, cur_y) in visited:
            continue

        # Check if we reached the end position
        if (cur_x, cur_y) == end:
            visited.add((cur_x, cur_y))
            process.append((cur_x, cur_y))
            break

        # Mark the current node as visited
        # Add the current node to the searching process
        visited.add((cur_x, cur_y))
        process.append((cur_x, cur_y))

        for dx, dy in directions:
            new_x, new_y = cur_x + dx, cur_y + dy

            # Check if new position is valid, unvisited, and a road (1)
            if (0 <= new_x < len(maze) and 0 <= new_y < len(maze[0]) and
                maze[new_x][new_y] == 1 and (new_x, new_y) not in visited):  # 1:road, 0:wall

                # Add the new position to the queue
                queue.append((new_x, new_y))
                # Record the path from the current node to the new node
                bfs_path[(new_x, new_y)] = (cur_x, cur_y)
                
    # Reconstruct the path from end to start
    path = []
    if end in bfs_path:  # Ensure a path exists
        pos = end
        while pos != start:
            path.append(pos)
            pos = bfs_path[pos]
        path.append(start)
        path.reverse()
    else:
        path = None  # No path exists

    return path, len(visited), process

def dijkstra_solver(maze, start, end):
    """
    Solves a maze using Dijkstra's algorithm to find the shortest path from start to end.

    Parameters:
    - maze (list of lists): 2D grid representing the maze, where 1 is a road (passable) and 0 is a wall (impassable).
    - start (tuple): Coordinates (x, y) for the starting point in the maze.
    - end (tuple): Coordinates (x, y) for the target end point in the maze.

    Returns:
    - path (list): List of tuples representing the shortest path from start to end, or None if no path exists.
    - visited (int): Count of visited node.
    - process (list): List of tuples representing the searching process in order.
    """

    # Get the maze dimensions
    rows, cols = len(maze), len(maze[0])

    # Initialize the distance to each cell as infinity
    distance = {}
    for i in range(rows):
        for j in range(cols):
            distance[(i, j)] = float('inf')
    # Set the starting cell distance to 0
    distance[start] = 0

    # Initialize the priority queue with the start cell and a distance of 0
    priority_queue = [(0, start)]

    # Set to track visited cells
    visited = set()
    directions = [(0, 1), (-1, 0), (0, -1), (1, 0)] # East, South, West, North

    # Dictionary to track the path from each cell to its previous cell
    dijkstra_path = {}
    # List to track the searching process
    process = []

    # Main Dijkstra's loop
    while priority_queue:
        cur_distance, cur_pos = heapq.heappop(priority_queue)

        # Check if we reached the end position
        if cur_pos == end:
            visited.add(cur_pos)
            process.append(cur_pos)
            break        

        # Skip this cell if it has already been visited
        if cur_pos in visited:
            continue

        # Mark the current cell as visited
        # Add the current node to the searching process
        visited.add(cur_pos)
        process.append(cur_pos)

        for dx, dy in directions:
            # Check if new position is valid, unvisited, and a road (1)
            new_x, new_y = cur_pos[0] + dx, cur_pos[1] + dy
            if (0 <= new_x < rows and 
                0 <= new_y < cols and 
                maze[new_x][new_y] == 1 and 
                (new_x, new_y) not in visited
                ):  # 1:road, 0:wall

                new_distance = cur_distance + 1

                # Update the neighbor's distance if this path is shorter
                if new_distance < distance[(new_x, new_y)]:
                    distance[(new_x, new_y)] = new_distance
                    dijkstra_path[(new_x, new_y)] = cur_pos # Track the path to this neighbor
                    heapq.heappush(priority_queue, (new_distance, (new_x, new_y)))
                    
    # Reconstruct the path from end to start
    path = []
    if end in dijkstra_path:  # Ensure a path exists
        pos = end
        while pos != start:
            path.append(pos)
            pos = dijkstra_path[pos]
        path.append(start)
        path.reverse()
    else:
        path = None  # No path exists

    return path, len(visited), process


def dfs_solver(maze, start, end):
    """
    Solves a maze using Depth-First Search (DFS) to find a path from start to end.

    Parameters:
    - maze (list of lists): 2D grid representing the maze, where 1 is a road (passable) and 0 is a wall (impassable).
    - start (tuple): Coordinates (x, y) for the starting point in the maze.
    - end (tuple): Coordinates (x, y) for the target end point in the maze.

    Returns:
    - path (list): List of tuples representing a path from start to end, or None if no path exists.
    - visited (int): Count of visited nodes.
    - process (list): List of tuples representing the searching process in order.
    """
    rows, cols = len(maze), len(maze[0])
    stack = [start]
    visited = set()
    came_from = {}
    process = []
    
    while stack:
        current = stack.pop()
        if current in visited:
            continue

        if current == end:
            visited.add(current)
            process.append(current)

            path = []
            step = current
            while step != start:
                path.append(step)
                step = came_from[step]
            path.append(start)
            path.reverse()
            return path, len(visited), process
        
        # Mark current node as visited and add it to the process
        visited.add(current)
        process.append(current)
        for dx, dy in [(-1, 0), (1, 0), (0, 1), (0, -1)]:  # Four possible directions
            nx, ny = current[0] + dx, current[1] + dy
            if 0 <= nx < rows and 0 <= ny < cols and maze[nx][ny] == 1 and (nx, ny) not in visited:
                stack.append((nx, ny))
                came_from[(nx, ny)] = current

    # If no path exists, return None
    return None, len(visited), process

def a_star_solver(maze, start, end):
    """
    Solves a maze using the A* (A-Star) algorithm to find the shortest path from start to end.

    Parameters:
    - maze (list of lists): 2D grid representing the maze, where 1 is a road (passable) and 0 is a wall (impassable).
    - start (tuple): Coordinates (x, y) for the starting point in the maze.
    - end (tuple): Coordinates (x, y) for the target end point in the maze.

    Returns:
    - path (list): List of tuples representing the shortest path from start to end, or None if no path exists.
    - visited (int): Count of visited nodes.
    - process (list): List of tuples representing the searching process in order.
    """
    rows, cols = len(maze), len(maze[0])

    # Heuristic function: use Manhattan distance
    def heuristic(cell, goal):
        return abs(cell[0] - goal[0]) + abs(cell[1] - goal[1])

    # Priority queue and dictionaries for path cost and tracking
    open_set = []
    heapq.heappush(open_set, (0, start))  # (priority, cell)
    came_from = {}  # Stores the path
    g_score = {start: 0}  # Cost from start to each cell
    f_score = {start: heuristic(start, end)}  # Total cost from start to goal through each cell
    visited = set()
    process = []

    while open_set:
        _, current = heapq.heappop(open_set)
        
        if current in visited:
            continue
        # If we reached the goal, reconstruct the path
        if current == end:
            visited.add(current)
            process.append(current)
            path = []
            while current in came_from:
                path.append(current)
                current = came_from[current]
            path.append(start)
            path.reverse()
            return path, len(visited), process # Return reversed path from start to end
        
        visited.add(current)
        process.append(current)
        x, y = current
        # Explore neighbors (up, down, left, right)
        for dx, dy in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
            neighbor = (x + dx, y + dy)

            # Check if the neighbor is within bounds and is a passable path and haven't been visited
            if (
                0 <= neighbor[0] < rows and 
                0 <= neighbor[1] < cols and 
                maze[neighbor[0]][neighbor[1]] == 1 and 
                neighbor not in visited
            ):
                # Tentative g_score
                tentative_g_score = g_score[current] + 1

                # If this path to neighbor is better, record it
                if neighbor not in g_score or tentative_g_score < g_score[neighbor]:
                    came_from[neighbor] = current
                    g_score[neighbor] = tentative_g_score
                    f_score[neighbor] = tentative_g_score + heuristic(neighbor, end)
                    # Push to priority queue if it's not there, or update if it is
                    heapq.heappush(open_set, (f_score[neighbor], neighbor))

    return None,len(visited), process  # No path found

