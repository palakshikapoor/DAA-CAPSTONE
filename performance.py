import csv
import random
import time
from pathlib import Path

from sorting import merge_sort_parcels
from knapsack import knapsack
from graph import build_graph
from dijkstra import dijkstra
from tsp import nearest_neighbor_tsp

BASE_DIR = Path(__file__).resolve().parent
RESULTS_DIR = BASE_DIR / "results"


def make_test_parcels(count):
    random.seed(42 + count)
    parcels = []
    for i in range(count):
        parcels.append({
            "parcel_id": f"T{i + 1}",
            "destination": "Sector 10",
            "weight": random.randint(1, 10),
            "priority": random.randint(1, 5),
            "deadline": f"{random.randint(8, 20):02d}:00",
            "value": random.randint(100, 1000)
        })
    return parcels


def make_test_graph(vertex_count):
    """Create a connected, weighted graph for repeatable Dijkstra tests."""
    rng = random.Random(1000 + vertex_count)
    graph = {f"Location {i}": [] for i in range(vertex_count)}

    # A chain guarantees that every vertex is reachable.
    for i in range(vertex_count - 1):
        u = f"Location {i}"
        v = f"Location {i + 1}"
        weight = rng.randint(1, 20)
        graph[u].append((v, weight))
        graph[v].append((u, weight))

    # Add extra edges to make the network more realistic.
    extra_edges = vertex_count * 2
    for _ in range(extra_edges):
        a, b = rng.sample(range(vertex_count), 2)
        u = f"Location {a}"
        v = f"Location {b}"
        if not any(neighbor == v for neighbor, _ in graph[u]):
            weight = rng.randint(1, 20)
            graph[u].append((v, weight))
            graph[v].append((u, weight))

    return graph


def make_metric_graph(graph, locations):
    """Build the complete graph of shortest-path distances between stops."""
    metric_graph = {location: [] for location in locations}
    for source in locations:
        distances, _ = dijkstra(graph, source)
        for destination in locations:
            if source != destination:
                metric_graph[source].append((destination, distances[destination]))
    return metric_graph


def measure_runtime(function):
    start = time.perf_counter()
    function()
    return (time.perf_counter() - start) * 1000


def run_performance_tests():
    RESULTS_DIR.mkdir(exist_ok=True)
    records = []

    print("\nPERFORMANCE TESTING")
    print("-" * 72)
    print(f"{'Algorithm':<22}{'Input size':<16}{'Runtime (ms)':<18}")
    print("-" * 72)

    # Parcel algorithms: Merge Sort and 0/1 Knapsack.
    parcel_sizes = [10, 50, 100, 200, 400]
    for size in parcel_sizes:
        parcels = make_test_parcels(size)
        sorting_time = measure_runtime(lambda: merge_sort_parcels(parcels))
        knapsack_time = measure_runtime(lambda: knapsack(parcels, 50))
        records.append({"algorithm": "Merge Sort", "input_size": size,
                        "runtime_ms": round(sorting_time, 6)})
        records.append({"algorithm": "0/1 Knapsack", "input_size": size,
                        "runtime_ms": round(knapsack_time, 6)})
        print(f"{'Merge Sort':<22}{size:<16}{sorting_time:<18.6f}")
        print(f"{'0/1 Knapsack':<22}{size:<16}{knapsack_time:<18.6f}")

    # Dijkstra: test increasingly large connected delivery networks.
    graph_sizes = [10, 50, 100, 200]
    for size in graph_sizes:
        test_graph = make_test_graph(size)
        source = "Location 0"
        dijkstra_time = measure_runtime(lambda: dijkstra(test_graph, source))
        records.append({"algorithm": "Dijkstra", "input_size": size,
                        "runtime_ms": round(dijkstra_time, 6)})
        print(f"{'Dijkstra':<22}{size:<16}{dijkstra_time:<18.6f}")

    # Nearest Neighbor TSP: test smaller stop sets because route planning
    # performs repeated shortest-path searches.
    tsp_sizes = [5, 10, 15, 20]
    base_graph = make_test_graph(25)
    all_locations = list(base_graph.keys())
    for size in tsp_sizes:
        locations = all_locations[:size]
        metric_graph = make_metric_graph(base_graph, locations)
        tsp_time = measure_runtime(
            lambda: nearest_neighbor_tsp(metric_graph, locations[0])
        )
        records.append({"algorithm": "Nearest Neighbor TSP", "input_size": size,
                        "runtime_ms": round(tsp_time, 6)})
        print(f"{'Nearest Neighbor TSP':<22}{size:<16}{tsp_time:<18.6f}")

    output_file = RESULTS_DIR / "runtime_results.csv"
    with output_file.open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(
            file, fieldnames=["algorithm", "input_size", "runtime_ms"]
        )
        writer.writeheader()
        writer.writerows(records)

    print("\nRuntime data saved to:", output_file)
    create_performance_charts(records)


def create_performance_charts(records):
    try:
        import matplotlib.pyplot as plt
    except ImportError:
        print("Matplotlib is not installed. Run: pip install matplotlib")
        print("Runtime data is still saved in results/runtime_results.csv")
        return

    def plot_algorithms(algorithms, title, xlabel, output_name):
        plt.figure(figsize=(9, 5))
        for algorithm in algorithms:
            points = [r for r in records if r["algorithm"] == algorithm]
            points.sort(key=lambda row: row["input_size"])
            if points:
                x_values = [r["input_size"] for r in points]
                y_values = [r["runtime_ms"] for r in points]
                plt.plot(x_values, y_values, marker="o", label=algorithm)
        plt.xlabel(xlabel)
        plt.ylabel("Execution time (milliseconds)")
        plt.title(title)
        plt.legend()
        plt.grid(True)
        plt.tight_layout()
        chart_path = RESULTS_DIR / output_name
        plt.savefig(chart_path, dpi=150)
        plt.close()
        print("Graph saved to:", chart_path)

    plot_algorithms(
        ["Merge Sort", "0/1 Knapsack"],
        "Parcel Algorithms Performance",
        "Number of parcels",
        "parcel_performance.png"
    )
    plot_algorithms(
        ["Dijkstra", "Nearest Neighbor TSP"],
        "Graph Algorithms Performance",
        "Number of vertices / delivery stops",
        "graph_performance.png"
    )

    # Combined dashboard containing all four algorithms in separate panels.
    fig, axes = plt.subplots(2, 2, figsize=(11, 8))
    chart_details = [
        ("Merge Sort", "Merge Sort", "Number of parcels"),
        ("0/1 Knapsack", "0/1 Knapsack", "Number of parcels"),
        ("Dijkstra", "Dijkstra", "Number of vertices"),
        ("Nearest Neighbor TSP", "Nearest Neighbor TSP", "Number of delivery stops")
    ]
    for axis, (algorithm, title, xlabel) in zip(axes.flat, chart_details):
        points = [r for r in records if r["algorithm"] == algorithm]
        points.sort(key=lambda row: row["input_size"])
        axis.plot(
            [r["input_size"] for r in points],
            [r["runtime_ms"] for r in points],
            marker="o"
        )
        axis.set_title(title)
        axis.set_xlabel(xlabel)
        axis.set_ylabel("Runtime (ms)")
        axis.grid(True)

    fig.suptitle("Mini-Courier Planner - Performance Overview")
    fig.tight_layout()
    combined_path = RESULTS_DIR / "performance_graph.png"
    fig.savefig(combined_path, dpi=150)
    plt.close(fig)
    print("Graph saved to:", combined_path)
