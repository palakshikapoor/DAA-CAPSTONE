# Mini-Courier Planner

A Python implementation of the Design and Analysis of Algorithms capstone assignment.

## Requirements
- Python 3.9 or later
- Matplotlib (needed to save performance graphs)

## How to run
1. Extract the project ZIP.
2. Open the extracted `Mini-Courier-Planner` folder in VS Code.
3. Open the VS Code terminal in that folder.
4. Install Matplotlib:

```bash
pip install matplotlib
```

5. Run the application:

```bash
python main.py
```

On some Windows installations, use:

```bash
py main.py
```

## Generate performance graphs
Choose **option 7 - Run performance tests** from the application menu. The program measures:
- Merge Sort with 10, 50, 100, 200 and 400 parcels.
- 0/1 Knapsack with the same parcel counts and a vehicle capacity of 50 kg for benchmarking.
- Dijkstra with delivery networks containing 10, 50, 100 and 200 locations.
- Nearest Neighbor TSP with 5, 10, 15 and 20 delivery stops.

The program automatically creates the `results` folder and saves:
- `results/runtime_results.csv` - measured runtime data for all four algorithms.
- `results/parcel_performance.png` - Merge Sort and Knapsack performance graph.
- `results/graph_performance.png` - Dijkstra and TSP performance graph.
- `results/performance_graph.png` - combined four-panel performance overview.

The times are measured on the computer running the program. They may differ between computers and runs. Use the actual values generated on your laptop in your submission; do not copy example timings from another person.

## Project modules
- `parcel_data.py`: reads and displays parcel data from CSV.
- `sorting.py`: Merge Sort, priority descending and deadline ascending.
- `knapsack.py`: 0/1 Knapsack using Dynamic Programming.
- `graph.py`: weighted undirected delivery graph.
- `dijkstra.py`: shortest paths from a source vertex.
- `tsp.py`: Nearest Neighbor TSP approximation.
- `performance.py`: runtime measurements and automatically saved charts.
- `main.py`: integrated menu-driven application.

## Algorithms and complexity
| Algorithm | Time complexity | Space complexity |
|---|---|---|
| Merge Sort | O(n log n) | O(n) |
| 0/1 Knapsack | O(nW) | O(nW) |
| Dijkstra with heap and adjacency list | O((V + E) log V) | O(V) auxiliary, excluding graph |
| Nearest Neighbor TSP in this implementation | Repeated Dijkstra searches; depends on V and E | Depends on graph and distance computations |

`n` = number of parcels, `W` = vehicle capacity, `V` = number of vertices, `E` = number of edges.

## Notes
- Priority is sorted from highest to lowest. If priorities are equal, earlier deadline comes first.
- Knapsack maximizes total parcel value subject to the vehicle's weight capacity.
- The TSP routine uses shortest-path distances between the warehouse and selected parcel destinations.
- Nearest Neighbor is an approximation heuristic; it does not guarantee the globally shortest tour.
- The sample data and graph are demonstration data. Replace them with verified real data if your instructor requires a real courier network.
- This is an academic prototype, not a live dispatch or navigation service.
