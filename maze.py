import random
from collections import deque

class Maze:
    def __init__(self, size=16, seed=None):
        self.size = size
        if seed is not None:
            random.seed(seed)

        self.grid = [['#' for _ in range(size)] for _ in range(size)]
        self.start = (1, 1)
        self.goal = (size - 2, size - 2)

        self.generate()

    def generate(self):
        """Génère un labyrinthe aléatoire avec garantie d’un chemin."""
        for i in range(self.size):
            for j in range(self.size):
                if (i, j) in [self.start, self.goal]:
                    self.grid[i][j] = '.'
                elif 0 < i < self.size - 1 and 0 < j < self.size - 1:
                    self.grid[i][j] = '.' if random.random() > 0.30 else '#'
                else:
                    self.grid[i][j] = '#'  # bords obligatoires

        while not self.path_exists():
            self.generate()

        sx, sy = self.start
        gx, gy = self.goal
        self.grid[sx][sy] = 'S'
        self.grid[gx][gy] = 'G'

    def path_exists(self):
        """Vérifie qu’un chemin existe entre S et G via BFS."""
        queue = deque([self.start])
        visited = set([self.start])

        while queue:
            x, y = queue.popleft()
            if (x, y) == self.goal:
                return True

            for nx, ny in [(x+1, y), (x-1, y), (x, y+1), (x, y-1)]:
                if 0 <= nx < self.size and 0 <= ny < self.size:
                    if self.grid[nx][ny] != '#' and (nx, ny) not in visited:
                        visited.add((nx, ny))
                        queue.append((nx, ny))

        return False

    def display(self):
        for row in self.grid:
            print("".join(row))

    def display_with_marks(self, explored=set(), path=[]):
        grid_copy = [row[:] for row in self.grid]

        for (x, y) in explored:
            if grid_copy[x][y] == '.':
                grid_copy[x][y] = 'p'

        for (x, y) in path:
            if grid_copy[x][y] in ['.', 'p']:
                grid_copy[x][y] = '*'

        for row in grid_copy:
            print("".join(row))

    def get_text_with_marks(self, explored=set(), path=[]):
        """Retourne le labyrinthe sous forme de texte (pour PNG)."""
        grid_copy = [row[:] for row in self.grid]

        for (x, y) in explored:
            if grid_copy[x][y] == '.':
                grid_copy[x][y] = 'p'

        for (x, y) in path:
            if grid_copy[x][y] in ['.', 'p']:
                grid_copy[x][y] = '*'

        return "\n".join("".join(row) for row in grid_copy)