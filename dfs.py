def dfs_search(maze):
    start = maze.start
    goal = maze.goal

    stack = [start]
    visited = set()
    parent = {}

    while stack:
        x, y = stack.pop()

        if (x, y) in visited:
            continue

        visited.add((x, y))

        if (x, y) == goal:
            return reconstruct_path(parent, start, goal), visited

        for nx, ny in [(x, y+1), (x+1, y), (x, y-1), (x-1, y)]:
            if 0 <= nx < maze.size and 0 <= ny < maze.size:
                if maze.grid[nx][ny] != '#' and (nx, ny) not in visited:
                    parent[(nx, ny)] = (x, y)
                    stack.append((nx, ny))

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