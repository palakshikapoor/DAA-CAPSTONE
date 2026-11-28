import csv
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "datasets"

def load_parcels(filename="small_data.csv"):
    """Load parcel records from a CSV file."""
    path = DATA_DIR / filename
    parcels = []
    with path.open("r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for row in reader:
            parcels.append({
                "parcel_id": row["parcel_id"],
                "destination": row["destination"],
                "weight": int(row["weight"]),
                "priority": int(row["priority"]),
                "deadline": row["deadline"],
                "value": int(row["value"])
            })
    return parcels

def display_parcels(parcels):
    print("\nPARCEL DETAILS")
    print("-" * 76)
    print(f"{'ID':<10}{'Destination':<15}{'Weight':<10}{'Priority':<10}{'Deadline':<12}{'Value':<10}")
    print("-" * 76)
    for p in parcels:
        print(f"{p['parcel_id']:<10}{p['destination']:<15}{p['weight']:<10}{p['priority']:<10}{p['deadline']:<12}{p['value']:<10}")
    print("-" * 76)
