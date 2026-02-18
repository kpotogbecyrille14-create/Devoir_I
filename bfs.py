from collections import deque

def bfs_search(maze):
    start = maze.start
    goal = maze.goal

    queue = deque([start])
    visited = set([start])
    parent = {}

    while queue:
        x, y = queue.popleft()

        if (x, y) == goal:
            return reconstruct_path(parent, start, goal), visited

        for nx, ny in [(x+1, y), (x-1, y), (x, y+1), (x, y-1)]:
            if 0 <= nx < maze.size and 0 <= ny < maze.size:
                if maze.grid[nx][ny] != '#' and (nx, ny) not in visited:
                    visited.add((nx, ny))
                    parent[(nx, ny)] = (x, y)
                    queue.append((nx, ny))

    return [], visited


def reconstruct_path(parent, start, goal):
    path = []
    node = goal

    while node != start:
        path.append(node)
        if node not in parent:
            return []
        node = parent[node]

    path.append(start)
    path.reverse()
    return path
