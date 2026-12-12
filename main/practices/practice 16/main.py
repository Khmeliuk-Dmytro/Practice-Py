graph_weighted = {
    'A': {'B': 3, 'C': 6, 'D': 1},
    'B': {'A': 3, 'E': 8},
    'C': {'A': 6, 'D': 4, 'E': 4},
    'D': {'A': 1, 'C': 4, 'E': 12},
    'E': {'B': 8, 'C': 4, 'D': 12}
}

def dijkstra(graph, start):
    distances = {node: float('inf') for node in graph}
    distances[start] = 0
    previous = {}
    visited = set()

    while len(visited) < len(graph):
        current = None
        min_distance = float('inf')

        for node in graph:
            if node not in visited and distances[node] < min_distance:
                min_distance = distances[node]
                current = node

        if current is None:
            break

        print(f"Current distance: {current}, weight: {distances[current]}")

        visited.add(current)

        for neighbor, weight in graph[current].items():
            new_distance = distances[current] + weight

            if new_distance < distances[neighbor]:
                distances[neighbor] = new_distance
                previous[neighbor] = current
                print(f"Updated distance: {new_distance}, weight: {weight}")

    print(f"Shortest path from {start}: {distances}")

    return distances, previous


def restore_path(previous, start, end):
    path = [end]

    while path[-1] != start:
        if path[-1] not in previous:
            return []

        path.append(previous[path[-1]])

    path.reverse()
    return path


if __name__ == '__main__':
    graph = graph_weighted

    distances, previous = dijkstra(graph, 'A')

    for node in graph:
        path = restore_path(previous, 'A', node)
        print(f"Path to {node}: {' -> '.join(path)}, Distance: {distances[node]}")
