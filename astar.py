import heapq

def manhattan(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])

def astar_search(maze):
    start = maze.start
    goal = maze.goal

    open_list = []
    heapq.heappush(open_list, (0, start))

    g = {start: 0}
    parent = {}
    explored = set()

    while open_list:
        _, current = heapq.heappop(open_list)

        if current in explored:
            continue

        explored.add(current)

        if current == goal:
            return reconstruct_path(parent, start, goal), explored

        x, y = current

        for nx, ny in [(x+1, y), (x-1, y), (x, y+1), (x, y-1)]:
            if 0 <= nx < maze.size and 0 <= ny < maze.size:
                if maze.grid[nx][ny] == '#':
                    continue

                tentative_g = g[current] + 1

                if (nx, ny) not in g or tentative_g < g[(nx, ny)]:
                    g[(nx, ny)] = tentative_g
                    f = tentative_g + manhattan((nx, ny), goal)
                    heapq.heappush(open_list, (f, (nx, ny)))
                    parent[(nx, ny)] = current

    return [], explored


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
