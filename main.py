from parcel_data import load_parcels, display_parcels
from sorting import merge_sort_parcels
from knapsack import knapsack
from graph import build_graph, display_graph
from dijkstra import dijkstra, reconstruct_path
from tsp import nearest_neighbor_tsp
from performance import run_performance_tests

VEHICLE_CAPACITY = 20
WAREHOUSE = "Warehouse"

def show_parcel_workflow():
    parcels = load_parcels()

    display_parcels(parcels)

    sorted_parcels = merge_sort_parcels(parcels)
    print("\nPARCELS SORTED BY PRIORITY AND DEADLINE")
    display_parcels(sorted_parcels)

    selected, total_weight, total_value, _ = knapsack(
        sorted_parcels, VEHICLE_CAPACITY
    )

    print("\nOPTIMAL BOX FILLING PLAN (0/1 KNAPSACK)")
    display_parcels(selected)
    print(f"Vehicle capacity : {VEHICLE_CAPACITY} kg")
    print(f"Selected weight  : {total_weight} kg")
    print(f"Total parcel value: Rs. {total_value}")

    return selected

def show_shortest_paths(graph):
    source = WAREHOUSE
    distances, previous = dijkstra(graph, source)

    print(f"\nSHORTEST PATHS FROM {source}")
    for destination in graph:
        if destination == source:
            continue
        path = reconstruct_path(previous, source, destination)
        print(f"\nDestination: {destination}")
        print("Path:", " -> ".join(path))
        print("Distance:", distances[destination], "km")

def show_delivery_route(graph, selected):
    destinations = sorted(set(p["destination"] for p in selected))
    route_graph = {key: value for key, value in graph.items()}

    # The sample graph contains all destinations used by the sample parcels.
    required = [WAREHOUSE] + destinations
    for location in required:
        if location not in route_graph:
            print(f"Destination {location} is not present in the graph.")
            return

    # TSP visits all graph vertices. Build a reduced complete graph whose
    # edge weights are shortest-path distances between required locations.
    from dijkstra import dijkstra
    reduced_graph = {location: [] for location in required}

    for source in required:
        distances, _ = dijkstra(graph, source)
        for destination in required:
            if source != destination:
                reduced_graph[source].append((destination, distances[destination]))

    route, distance = nearest_neighbor_tsp(reduced_graph, WAREHOUSE)
    print("\nAPPROXIMATE DELIVERY ROUTE (NEAREST NEIGHBOR TSP)")
    print(" -> ".join(route))
    print(f"Approximate total route distance: {distance} km")

def main():
    print("=" * 65)
    print("             MINI-COURIER PLANNER")
    print("=" * 65)

    graph = build_graph()

    while True:
        print("\nMAIN MENU")
        print("1. Display parcel data")
        print("2. Sort parcels and create optimal packing plan")
        print("3. Display delivery graph")
        print("4. Find shortest paths using Dijkstra")
        print("5. Generate approximate delivery route using TSP")
        print("6. Run complete courier planning system")
        print("7. Run performance tests")
        print("0. Exit")

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            display_parcels(load_parcels())

        elif choice == "2":
            show_parcel_workflow()

        elif choice == "3":
            display_graph(graph)

        elif choice == "4":
            show_shortest_paths(graph)

        elif choice == "5":
            selected = show_parcel_workflow()
            show_delivery_route(graph, selected)

        elif choice == "6":
            selected = show_parcel_workflow()
            show_shortest_paths(graph)
            show_delivery_route(graph, selected)

        elif choice == "7":
            run_performance_tests()

        elif choice == "0":
            print("Thank you for using Mini-Courier Planner!")
            break

        else:
            print("Invalid choice. Please enter a number from 0 to 7.")

if __name__ == "__main__":
    main()
