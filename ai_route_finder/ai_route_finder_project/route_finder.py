"""
AI Route Finder - Comparison of Search Algorithms
Algorithms: A*, BFS, DFS, Greedy Best-First Search
"""

import heapq
from collections import deque
import time
import math


# ─────────────────────────────────────────
#  GRAPH DEFINITION
# ─────────────────────────────────────────

# City coordinates (for heuristic calculations)
CITY_COORDS = {
    "Mumbai":    (19.07, 72.87),
    "Pune":      (18.52, 73.85),
    "Nashik":    (19.99, 73.79),
    "Aurangabad":(19.87, 75.34),
    "Nagpur":    (21.14, 79.08),
    "Amravati":  (20.93, 77.75),
    "Kolhapur":  (16.70, 74.24),
    "Solapur":   (17.68, 75.90),
    "Latur":     (18.40, 76.56),
    "Nanded":    (19.16, 77.31),
}

# Graph: { city: [(neighbor, distance_km), ...] }
GRAPH = {
    "Mumbai":    [("Pune", 150), ("Nashik", 167)],
    "Pune":      [("Mumbai", 150), ("Nashik", 211), ("Solapur", 247), ("Kolhapur", 228)],
    "Nashik":    [("Mumbai", 167), ("Pune", 211), ("Aurangabad", 185)],
    "Aurangabad":[("Nashik", 185), ("Nagpur", 394), ("Latur", 200), ("Nanded", 270)],
    "Nagpur":    [("Aurangabad", 394), ("Amravati", 150)],
    "Amravati":  [("Nagpur", 150), ("Aurangabad", 220)],
    "Kolhapur":  [("Pune", 228), ("Solapur", 246)],
    "Solapur":   [("Pune", 247), ("Kolhapur", 246), ("Latur", 110)],
    "Latur":     [("Solapur", 110), ("Aurangabad", 200), ("Nanded", 120)],
    "Nanded":    [("Latur", 120), ("Aurangabad", 270)],
}


# ─────────────────────────────────────────
#  HEURISTIC (Haversine Distance)
# ─────────────────────────────────────────

def haversine(city1: str, city2: str) -> float:
    """Straight-line distance between two cities (km)."""
    lat1, lon1 = CITY_COORDS[city1]
    lat2, lon2 = CITY_COORDS[city2]
    R = 6371
    dlat = math.radians(lat2 - lat1)
    dlon = math.radians(lon2 - lon1)
    a = math.sin(dlat/2)**2 + math.cos(math.radians(lat1)) * math.cos(math.radians(lat2)) * math.sin(dlon/2)**2
    return R * 2 * math.asin(math.sqrt(a))


# ─────────────────────────────────────────
#  RESULT DATACLASS
# ─────────────────────────────────────────

class SearchResult:
    def __init__(self, algorithm, path, cost, nodes_explored, time_taken):
        self.algorithm      = algorithm
        self.path           = path
        self.cost           = cost          # total km
        self.nodes_explored = nodes_explored
        self.time_taken     = time_taken    # seconds

    def __str__(self):
        path_str = " → ".join(self.path) if self.path else "No path found"
        return (
            f"\n{'='*55}\n"
            f"  Algorithm      : {self.algorithm}\n"
            f"  Path           : {path_str}\n"
            f"  Total Distance : {self.cost:.1f} km\n"
            f"  Nodes Explored : {self.nodes_explored}\n"
            f"  Time Taken     : {self.time_taken*1000:.3f} ms\n"
            f"{'='*55}"
        )


# ─────────────────────────────────────────
#  ALGORITHM 1 — A* SEARCH
# ─────────────────────────────────────────

def astar(start: str, goal: str) -> SearchResult:
    """
    A* Search: f(n) = g(n) + h(n)
    g(n) = actual cost from start
    h(n) = haversine heuristic to goal
    Guarantees optimal path.
    """
    t0 = time.perf_counter()
    nodes_explored = 0

    # (f_cost, g_cost, current_city, path)
    heap = [(haversine(start, goal), 0, start, [start])]
    visited = {}

    while heap:
        f, g, current, path = heapq.heappop(heap)

        if current in visited and visited[current] <= g:
            continue
        visited[current] = g
        nodes_explored += 1

        if current == goal:
            return SearchResult("A* Search", path, g, nodes_explored, time.perf_counter() - t0)

        for neighbor, dist in GRAPH.get(current, []):
            new_g = g + dist
            new_f = new_g + haversine(neighbor, goal)
            heapq.heappush(heap, (new_f, new_g, neighbor, path + [neighbor]))

    return SearchResult("A* Search", [], float('inf'), nodes_explored, time.perf_counter() - t0)


# ─────────────────────────────────────────
#  ALGORITHM 2 — BFS (Breadth-First Search)
# ─────────────────────────────────────────

def bfs(start: str, goal: str) -> SearchResult:
    """
    BFS: Explores level by level.
    Finds shortest path in terms of hops (not necessarily km).
    """
    t0 = time.perf_counter()
    nodes_explored = 0

    queue = deque([(start, [start], 0)])
    visited = set()

    while queue:
        current, path, cost = queue.popleft()

        if current in visited:
            continue
        visited.add(current)
        nodes_explored += 1

        if current == goal:
            return SearchResult("BFS", path, cost, nodes_explored, time.perf_counter() - t0)

        for neighbor, dist in GRAPH.get(current, []):
            if neighbor not in visited:
                queue.append((neighbor, path + [neighbor], cost + dist))

    return SearchResult("BFS", [], float('inf'), nodes_explored, time.perf_counter() - t0)


# ─────────────────────────────────────────
#  ALGORITHM 3 — DFS (Depth-First Search)
# ─────────────────────────────────────────

def dfs(start: str, goal: str) -> SearchResult:
    """
    DFS: Explores as deep as possible before backtracking.
    Not guaranteed to find shortest path.
    """
    t0 = time.perf_counter()
    nodes_explored = 0

    stack = [(start, [start], 0)]
    visited = set()

    while stack:
        current, path, cost = stack.pop()

        if current in visited:
            continue
        visited.add(current)
        nodes_explored += 1

        if current == goal:
            return SearchResult("DFS", path, cost, nodes_explored, time.perf_counter() - t0)

        for neighbor, dist in GRAPH.get(current, []):
            if neighbor not in visited:
                stack.append((neighbor, path + [neighbor], cost + dist))

    return SearchResult("DFS", [], float('inf'), nodes_explored, time.perf_counter() - t0)


# ─────────────────────────────────────────
#  ALGORITHM 4 — GREEDY BEST-FIRST SEARCH
# ─────────────────────────────────────────

def greedy_bfs(start: str, goal: str) -> SearchResult:
    """
    Greedy Best-First Search: f(n) = h(n) only (ignores actual cost).
    Fast but not guaranteed optimal.
    """
    t0 = time.perf_counter()
    nodes_explored = 0

    heap = [(haversine(start, goal), start, [start], 0)]
    visited = set()

    while heap:
        h, current, path, cost = heapq.heappop(heap)

        if current in visited:
            continue
        visited.add(current)
        nodes_explored += 1

        if current == goal:
            return SearchResult("Greedy Best-First", path, cost, nodes_explored, time.perf_counter() - t0)

        for neighbor, dist in GRAPH.get(current, []):
            if neighbor not in visited:
                heapq.heappush(heap, (haversine(neighbor, goal), neighbor, path + [neighbor], cost + dist))

    return SearchResult("Greedy Best-First", [], float('inf'), nodes_explored, time.perf_counter() - t0)


# ─────────────────────────────────────────
#  COMPARISON RUNNER
# ─────────────────────────────────────────

def compare_all(start: str, goal: str):
    print(f"\n{'#'*55}")
    print(f"  AI ROUTE FINDER — Comparing All Algorithms")
    print(f"  Source : {start}")
    print(f"  Target : {goal}")
    print(f"{'#'*55}")

    algorithms = [astar, bfs, dfs, greedy_bfs]
    results = []

    for algo in algorithms:
        result = algo(start, goal)
        print(result)
        results.append(result)

    # Summary table
    print(f"\n{'─'*55}")
    print(f"  {'ALGORITHM':<22} {'DISTANCE':>10} {'NODES':>8} {'TIME (ms)':>10}")
    print(f"{'─'*55}")
    for r in results:
        dist = f"{r.cost:.1f} km" if r.cost != float('inf') else "No path"
        print(f"  {r.algorithm:<22} {dist:>10} {r.nodes_explored:>8} {r.time_taken*1000:>9.3f}")
    print(f"{'─'*55}")

    # Best algorithm
    valid = [r for r in results if r.cost != float('inf')]
    if valid:
        best = min(valid, key=lambda r: r.cost)
        fastest = min(valid, key=lambda r: r.time_taken)
        print(f"\n  ✅ Most Optimal Path  : {best.algorithm} ({best.cost:.1f} km)")
        print(f"  ⚡ Fastest Algorithm   : {fastest.algorithm} ({fastest.time_taken*1000:.3f} ms)")
    print()


# ─────────────────────────────────────────
#  INTERACTIVE CLI
# ─────────────────────────────────────────

def interactive():
    cities = sorted(CITY_COORDS.keys())
    print("\n📍 Available Cities:")
    for i, c in enumerate(cities, 1):
        print(f"   {i:2}. {c}")

    while True:
        print("\nEnter city names (or 'q' to quit):")
        src = input("  Start city : ").strip().title()
        if src.lower() == 'q':
            break
        dst = input("  Goal  city : ").strip().title()
        if dst.lower() == 'q':
            break

        if src not in CITY_COORDS:
            print(f"  ❌ '{src}' not found. Try again.")
            continue
        if dst not in CITY_COORDS:
            print(f"  ❌ '{dst}' not found. Try again.")
            continue
        if src == dst:
            print("  ⚠️  Start and goal are the same city!")
            continue

        compare_all(src, dst)


# ─────────────────────────────────────────
#  MAIN
# ─────────────────────────────────────────

if __name__ == "__main__":
    print("=" * 55)
    print("   🗺️  AI ROUTE FINDER — Search Algorithm Comparison")
    print("=" * 55)

    # Demo runs
    print("\n[ DEMO RUN 1 ]")
    compare_all("Mumbai", "Nagpur")

    print("\n[ DEMO RUN 2 ]")
    compare_all("Kolhapur", "Nanded")

    # Interactive mode
    print("\n" + "="*55)
    print("  INTERACTIVE MODE — Find your own route!")
    print("="*55)
    interactive()
