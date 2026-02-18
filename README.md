# Devoir I — Algorithmes de Recherche dans un Labyrinthe  
Projet réalisé dans le cadre du cours **INF‑5183 – Fondements de l’Intelligence Artificielle (UQO)**.

## Objectif du projet
L’objectif de ce travail est d’implémenter et de comparer trois algorithmes de recherche classiques (DFS, BFS et A*) afin de trouver un chemin entre deux points dans un labyrinthe 16x16 généré aléatoirement.  
Le projet permet de mettre en pratique les notions de recherche informée et non informée vues dans le cours.

---

## Structure du projet

Le dépôt contient les fichiers suivants :

- **maze.py** — génération du labyrinthe et fonctions d’affichage  
- **dfs.py** — implémentation de l’algorithme DFS  
- **bfs.py** — implémentation de l’algorithme BFS  
- **astar.py** — implémentation de l’algorithme A*  
- **main.py** — exécution principale, affichage des résultats et statistiques  
- **export_png.py** — génération automatique des images PNG  
- **README.md** — documentation du projet  

---

## Fonctionnalités principales

- Génération d’un labyrinthe **16x16** avec murs aléatoires  
- Garantie qu’un chemin existe entre **S** (départ) et **G** (arrivée)  
- Implémentation complète de **DFS**, **BFS** et **A\***  
- Affichage :
  - de l’exploration (`p`)
  - du chemin solution (`*`)
- Calcul automatique des statistiques :
  - nombre de nœuds explorés  
  - longueur du chemin  
  - temps d’exécution  
- Génération d’un **tableau comparatif** (PNG)  
- Génération d’une image combinée du labyrinthe + exploration + solution  

---

## Exécution

Depuis un terminal, exécuter simplement :

```bash

