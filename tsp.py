from dijkstra import dijkstra

def nearest_neighbor_tsp(graph, start):
    """
    Approximate a delivery tour using the Nearest Neighbor method.
    At each step, visit the unvisited destination with the smallest
    shortest-path distance from the current location, then return to start.

    The method is a heuristic and does not guarantee the optimal TSP tour.
    """
    if start not in graph:
        raise ValueError("Starting location is not present in the graph.")

    unvisited = set(graph.keys())
    unvisited.remove(start)

    route = [start]
    total_distance = 0
    current = start

    while unvisited:
        distances, _ = dijkstra(graph, current)
        next_location = min(unvisited, key=lambda place: distances[place])

        if distances[next_location] == float("inf"):
            raise ValueError("Some delivery locations are disconnected.")

        total_distance += distances[next_location]
        route.append(next_location)
        unvisited.remove(next_location)
        current = next_location

    distances, _ = dijkstra(graph, current)
    return_distance = distances[start]

    if return_distance == float("inf"):
        raise ValueError("Cannot return to the warehouse.")

    total_distance += return_distance
    route.append(start)

    return route, total_distance
