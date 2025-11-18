# voltorb_solver.py
from itertools import product
from collections import Counter, defaultdict

# Domain possible par case: 0 (Voltorbe), 1, 2, 3
VALUES = [0,1,2,3]
N = 5

def row_possibilities_for_pattern(sum_target, zeros_target):
    """Génère toutes les combinaisons de 5 valeurs (0..3) dont la somme et le nombre de zéros conviennent."""
    # brute-force sur 4^5=1024 combinaisons : c'est trivial
    res = []
    for comb in product(VALUES, repeat=N):
        if sum(comb) == sum_target and comb.count(0) == zeros_target:
            res.append(tuple(comb))
    return res

def build_poss_by_rows(row_sums, row_zeros, col_sums, col_zeros):
    """Construit par backtracking toutes les grilles compatibles avec les contraintes lignes+colonnes.
       row_sums, row_zeros : listes de longueur N
       col_sums, col_zeros : listes de longueur N
    """
    # Pré-calculer les options par ligne pour réduire le branching
    row_opts = [row_possibilities_for_pattern(row_sums[r], row_zeros[r]) for r in range(N)]
    solutions = []

    # state de colonnes partiellement construites: pour chaque colonne, track sum et zeros déjà utilisés
    col_sum_partial = [0]*N
    col_zero_partial = [0]*N

    def backtrack(row_index, current_grid):
        if row_index == N:
            # vérifier contraintes colonnes finales (nécessaire si pruning incomplet)
            for c in range(N):
                if col_sum_partial[c] != col_sums[c] or col_zero_partial[c] != col_zeros[c]:
                    return
            solutions.append(tuple(tuple(r) for r in current_grid))
            return

        for candidate_row in row_opts[row_index]:
            # early prune: vérifier que l'ajout de cette ligne ne fait pas dépasser les contraintes colonnes
            ok = True
            for c, val in enumerate(candidate_row):
                s = col_sum_partial[c] + val
                z = col_zero_partial[c] + (1 if val==0 else 0)
                # si on dépasse la somme ou le nombre de zeros, prune
                if s > col_sums[c] or z > col_zeros[c]:
                    ok = False
                    break
            if not ok:
                continue
            # appliquer
            for c, val in enumerate(candidate_row):
                col_sum_partial[c] += val
                col_zero_partial[c] += (1 if val==0 else 0)
            current_grid.append(candidate_row)
            backtrack(row_index+1, current_grid)
            current_grid.pop()
            for c, val in enumerate(candidate_row):
                col_sum_partial[c] -= val
                col_zero_partial[c] -= (1 if val==0 else 0)

    backtrack(0, [])
    return solutions

def compute_probabilities(solutions):
    """À partir de la liste des solutions (grilles), calcule la probabilité par case pour chaque valeur et l'espérance."""
    if not solutions:
        return None
    total = len(solutions)
    counts = [[Counter() for _ in range(N)] for __ in range(N)]
    for sol in solutions:
        for r in range(N):
            for c in range(N):
                counts[r][c][sol[r][c]] += 1
    probs = [[{v: counts[r][c][v]/total for v in VALUES} for c in range(N)] for r in range(N)]
    expectation = [[sum(v * probs[r][c][v] for v in VALUES) for c in range(N)] for r in range(N)]
    return {"total_solutions": total, "probs": probs, "expectation": expectation}

# Exemple d'utilisation
if __name__ == "__main__":
    # Exemple : on suppose que tu as déjà ces indices
    row_sums = [6, 4, 7, 3, 5]    # somme des valeurs par ligne
    row_zeros = [1, 2, 0, 1, 1]   # nombre de voltorbes par ligne
    col_sums = [5, 6, 4, 7, 3]
    col_zeros = [1, 1, 2, 0, 1]

    sols = build_poss_by_rows(row_sums, row_zeros, col_sums, col_zeros)
    print("Nombre de solutions compatibles :", len(sols))
    res = compute_probabilities(sols)
    if res is None:
        print("Aucune solution.")
    else:
        for r in range(N):
            exp_row = ["{:.3f}".format(res["expectation"][r][c]) for c in range(N)]
            print("Espérances ligne", r, ":", exp_row)
        print("Solutions totales:", res["total_solutions"])
