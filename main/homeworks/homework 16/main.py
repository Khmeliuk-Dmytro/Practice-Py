from collections import deque
import heapq


def bfs(graph, start):
    visited = set()
    queue = deque([start])
    visited.add(start)

    while queue:
        node = queue.popleft()
        print(f"BFS відвідано: {node}")
        for neighbor in graph[node]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)


def dfs(graph, start, visited=None):
    if visited is None:
        visited = set()

    visited.add(start)
    print(f"DFS відвідано: {start}")
    for neighbor in graph[start]:
        if neighbor not in visited:
            dfs(graph, neighbor, visited)


def dijkstra(weighted_graph, start, target):
    distances = {node: float("inf") for node in weighted_graph}
    distances[start] = 0
    pq = [(0, start)]

    while pq:
        current_dist, current_node = heapq.heappop(pq)

        if current_dist > distances[current_node]:
            continue

        if current_node == target:
            return current_dist

        for neighbor, weight in weighted_graph[current_node]:
            distance = current_dist + weight
            if distance < distances[neighbor]:
                distances[neighbor] = distance
                heapq.heappush(pq, (distance, neighbor))

    return float("inf")


if __name__ == "__main__":
    graph = [
        [1, 2],
        [3, 4],
        [5],
        [],
        [5],
        [],
    ]
    start = 0

    print("Для обходу графу ушир:")
    bfs(graph, start)

    print("\nДля пошуку углиб:")
    dfs(graph, start)

    delivery_graph = {
        0: [(1, 4), (2, 2)],
        1: [(3, 5), (4, 10)],
        2: [(1, 1), (3, 8)],
        3: [(4, 3)],
        4: [],
    }
