def build_graph():
    """
    Weighted undirected graph.
    Each edge represents distance in kilometres.
    """
    edges = [
        ("Warehouse", "Sector 10", 4),
        ("Warehouse", "Sector 15", 7),
        ("Warehouse", "Cyber City", 10),
        ("Sector 10", "Sector 15", 3),
        ("Sector 10", "Sector 21", 6),
        ("Sector 15", "Sector 21", 4),
        ("Sector 15", "Cyber City", 5),
        ("Sector 21", "Cyber City", 2),
        ("Sector 21", "MG Road", 5),
        ("Cyber City", "MG Road", 3)
    ]

    graph = {}
    for u, v, distance in edges:
        graph.setdefault(u, []).append((v, distance))
        graph.setdefault(v, []).append((u, distance))
    return graph

def display_graph(graph):
    print("\nDELIVERY NETWORK (ADJACENCY LIST)")
    for location in graph:
        neighbors = ", ".join(
            f"{neighbor} ({distance} km)"
            for neighbor, distance in graph[location]
        )
        print(f"{location}: {neighbors}")
