from maze import Maze
from dfs import dfs_search
from bfs import bfs_search
from astar import astar_search
from export_png import save_table_as_png, save_combined_png
import time

def run_algorithm(name, func, maze):
    print(f"\n=== {name} ===")

    start_time = time.time()
    path, explored = func(maze)
    duration = (time.time() - start_time) * 1000  # ms

    print("\nExploration :")
    maze.display_with_marks(explored=explored, path=[])

    print("\nSolution :")
    maze.display_with_marks(explored=set(), path=path)

    print("\nChemin :")
    if path:
        print(" -> ".join([f"({x},{y})" for x, y in path]))
    else:
        print("Aucun chemin trouvé.")

    print(f"\nNoeuds explorés : {len(explored)}")
    print(f"Longueur du chemin : {len(path)}")
    print(f"Temps : {duration:.3f} ms")

    return {
        "algo": name,
        "nodes": len(explored),
        "length": len(path),
        "time": duration,
        "explored": explored,
        "path": path
    }


def print_comparative_table(results):
    print("\n" + "="*70)
    print("TABLEAU COMPARATIF DES ALGORITHMES".center(70))
    print("="*70)

    header = f"| {'Algorithme':<12} | {'Noeuds explorés':<15} | {'Longueur chemin':<17} | {'Temps (ms)':<12} |"
    print("-"*70)
    print(header)
    print("-"*70)

    for r in results:
        row = f"| {r['algo']:<12} | {r['nodes']:<15} | {r['length']:<17} | {r['time']:<12.3f} |"
        print(row)

    print("-"*70)


def main():
    maze = Maze(size=16)

    print("\n=== Labyrinthe généré ===")
    maze.display()

    results = []
    results.append(run_algorithm("DFS", dfs_search, maze))
    results.append(run_algorithm("BFS", bfs_search, maze))
    results.append(run_algorithm("A*", astar_search, maze))

    print_comparative_table(results)

    save_table_as_png(results, "comparatif.png")

    lab_txt = maze.get_text_with_marks()
    exp_txt = maze.get_text_with_marks(explored=results[0]["explored"])
    sol_txt = maze.get_text_with_marks(path=results[0]["path"])

    save_combined_png(lab_txt, exp_txt, sol_txt, "labyrinthe_combine.png")


if __name__ == "__main__":
    main()