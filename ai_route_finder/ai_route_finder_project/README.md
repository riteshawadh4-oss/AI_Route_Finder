# 🗺️ AI Route Finder — Search Algorithm Comparison

A Python AI project that finds the best route between cities using **4 classic search algorithms**, compares their performance, and displays results side-by-side.

---

## 🧠 Algorithms Implemented

| Algorithm | Type | Optimal? | Strategy |
|---|---|---|---|
| **A\*** | Informed | ✅ Yes | `f(n) = g(n) + h(n)` — balances cost + heuristic |
| **BFS** | Uninformed | ✅ Yes (hops) | Level-by-level exploration |
| **DFS** | Uninformed | ❌ No | Deep dive before backtracking |
| **Greedy Best-First** | Informed | ❌ No | `f(n) = h(n)` — heuristic only, fastest |

---

## 📦 Project Structure

```
ai_route_finder/
├── route_finder.py     # Main project file (all algorithms)
└── README.md
```

---

## 🚀 How to Run

```bash
python route_finder.py
```

No external dependencies required — pure Python standard library only!

---

## 🗺️ City Graph (Maharashtra, India)

```
Mumbai ──150── Pune ──228── Kolhapur
  │              │               │
 167            247             246
  │              │               │
Nashik ──211──  Solapur ──110── Latur
  │                               │
 185                             120
  │                               │
Aurangabad ──270────────────── Nanded
  │
 394
  │
Nagpur ──150── Amravati
```

---

## 📊 Sample Output

```
#######################################################
  AI ROUTE FINDER — Comparing All Algorithms
  Source : Mumbai
  Target : Nagpur
#######################################################

=======================================================
  Algorithm      : A* Search
  Path           : Mumbai → Nashik → Aurangabad → Nagpur
  Total Distance : 746.0 km
  Nodes Explored : 5
  Time Taken     : 0.043 ms
=======================================================

───────────────────────────────────────────────────────
  ALGORITHM              DISTANCE    NODES   TIME (ms)
───────────────────────────────────────────────────────
  A* Search               746.0 km       5     0.043
  BFS                     746.0 km       8     0.021
  DFS                     746.0 km       6     0.018
  Greedy Best-First       746.0 km       4     0.031
───────────────────────────────────────────────────────

  ✅ Most Optimal Path  : A* Search (746.0 km)
  ⚡ Fastest Algorithm  : DFS (0.018 ms)
```

---

## 🔑 Key Concepts

- **Heuristic**: Haversine formula (great-circle distance between GPS coords)
- **Graph**: Weighted undirected graph of cities with real distances
- **Priority Queue**: Used by A* and Greedy BFS via `heapq`
- **Deque**: Used by BFS for O(1) popleft operations
- **Stack**: Used by DFS (LIFO via Python list)

---

## 🧩 Extend the Project

1. **Add more cities** — Extend `CITY_COORDS` and `GRAPH`
2. **Visualize** — Use `matplotlib` or `networkx` to draw the graph
3. **Weighted BFS** — Convert to Dijkstra's algorithm
4. **Bidirectional A\*** — Search from both ends simultaneously
