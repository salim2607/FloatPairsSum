# TP4 — Optimisation Combinatoire Multi-objectif
### `FloatPairsSum` avec jMetalPy

---

## 📋 Description du problème

Le problème **FloatPairsSum** est un problème d'optimisation **bi-objectif** sur des variables réelles.

- **Entrée** : un vecteur de `n` flottants dans `[min_value, max_value]`
- Chaque flottant est converti en **bit** : `1` si > 0, `0` sinon
- **Objectif 1 — FloatPairs** : maximiser le nombre de transitions `01` et `10` dans la chaîne binaire (→ minimiser `-nb_transitions`)
- **Objectif 2 — FloatSum** : maximiser la somme des flottants (→ minimiser `-sum`)

Ces deux objectifs sont **en conflit** : favoriser les transitions `01`/`10` implique d'alterner signes positifs et négatifs, ce qui tire la somme vers 0, tandis que maximiser la somme pousse vers tous les flottants positifs (moins de transitions).

---

## ⚙️ Configuration utilisée

| Paramètre | Valeur |
|-----------|--------|
| Nombre de variables | 50 |
| Plage de valeurs | [-10, 10] |
| Algorithme | NSGA-II |
| Taille de population | 100 |
| Taille de la descendance | 100 |
| Croisement | SBX (prob. 0.9) |
| Mutation | Polynomial (prob. 0.1) |
| Évaluations max. | 1000 |
| Critère d'arrêt | `StoppingByEvaluations` |

---

## 🚀 Installation & Exécution

### Prérequis

```bash
pip install jmetalpy
```

### Lancer le TP

```bash
python TP4_FloatPairsSum.py
```

### Fichiers générés

| Fichier | Contenu |
|---------|---------|
| `FUN.NSGAII` | Valeurs des objectifs du front Pareto |
| `VAR.NSGAII` | Variables des solutions du front Pareto |

---

## ✅ Checklist du TP

### 🔧 Mise en place
- [ ] Installer `jmetalpy` et ses dépendances
- [ ] Vérifier que le fichier `TP4_FloatPairsSum.py` est accessible
- [ ] Comprendre la structure de la classe `Problem` de jMetalPy

### 📐 Compréhension du problème
- [ ] Comprendre la conversion flottant → bit (`>0` → `1`, sinon `0`)
- [ ] Comprendre le calcul de `FloatPairs` (comptage de `"01"` et `"10"`)
- [ ] Comprendre le calcul de `FloatSum` (somme des variables)
- [ ] Identifier pourquoi les deux objectifs sont **en conflit**
- [ ] Justifier le signe négatif (on minimise `-objectif` pour maximiser)

### 🧬 Algorithme NSGA-II
- [ ] Comprendre le rôle du **dominance-depth** (classement par fronts)
- [ ] Comprendre le rôle du **crowding distance** (diversité)
- [ ] Comprendre le **tournoi binaire** comme opérateur de sélection
- [ ] Identifier les paramètres à faire varier (population, évaluations, probas)

### 📊 Résultats & Analyse
- [ ] Exécuter NSGA-II et observer les solutions affichées
- [ ] Lire et interpréter le fichier `FUN.NSGAII`
- [ ] Calculer et interpréter l'**hypervolume** (référence `[0, 0]`)
- [ ] Visualiser le front Pareto obtenu (objectif 1 vs objectif 2)

### 🔁 Expérimentations (extensions)
- [ ] Tester avec **SPEA2** à la place de NSGA-II
- [ ] Tester avec **IBEA**
- [ ] Augmenter `max_evaluations` (ex : 5000, 10000) et observer l'impact
- [ ] Modifier la taille de la population (ex : 50, 200)
- [ ] Modifier `number_of_floats` (ex : 20, 100) et analyser le front
- [ ] Comparer les hypervolumes entre algorithmes

### 📈 Indicateurs de qualité
- [ ] Comprendre ce que mesure l'**hypervolume**
- [ ] Comprendre pourquoi le point de référence `[0, 0]` est choisi
- [ ] Identifier d'autres métriques possibles (Spread, ε-indicator…)

---

## 🧠 Points clés à retenir

> **Front Pareto** : ensemble des solutions non dominées — aucune solution du front ne peut être améliorée sur un objectif sans dégrader l'autre.

> **Dominance** : z domine z' si z est ≤ sur tous les critères et strictement < sur au moins un.

> **Hypervolume** : mesure l'espace objectif couvert par le front Pareto par rapport à un point de référence. Plus il est grand, meilleure est l'approximation.

---

## 📚 Références

- Deb et al. (2002) — *A Fast and Elitist Multiobjective Genetic Algorithm: NSGA-II*
- Zitzler et al. (2001) — *SPEA2: Improving the Strength Pareto Evolutionary Algorithm*
- jMetalPy documentation : https://github.com/jMetal/jMetalPy
