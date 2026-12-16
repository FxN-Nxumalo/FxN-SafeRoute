# Question 2.5 - Prepare vehicle records

sizes = [1000, 50000]
datasets = {}

for size in sizes:
    vehicle_list = [{"fleet": f"AMB{i}", "status": "Available"} for i in range(size)]
    vehicle_dict = {v["fleet"]: v for v in vehicle_list}

    datasets[size] = (vehicle_list, vehicle_dict)

    print("Created", size, "vehicle records")
  def linear_search(vehicle_list, fleet_number):
    for vehicle in vehicle_list:
        if vehicle["fleet"] == fleet_number:
            return vehicle
    return None

# Test the function
print(linear_search(datasets[1000][0], "AMB999"))
# Step 3 - Compare vehicle lookup performance

import timeit

for size in sizes:
    vehicle_list, vehicle_dict = datasets[size]
    target = f"AMB{size - 1}"

    # Measure linear search
    list_time = timeit.timeit(
        lambda: linear_search(vehicle_list, target),
        number=1000
    )

    # Measure hash table lookup
    dict_time = timeit.timeit(
        lambda: vehicle_dict.get(target),
        number=1000
    )

    print(f"\nDataset: {size} vehicles")
    print("List lookup:", round(list_time / 1000 * 1000000, 3), "µs")
    print("Hash Table lookup:", round(dict_time / 1000 * 1000000, 3), "µs")
  # Step 4 - Performance Analysis

# The results show that hash table lookup is significantly
# faster than linear search for both dataset sizes.

# For 1,000 vehicles:
# Linear search: 82.416 microseconds
# Hash table: 0.12 microseconds

# For 50,000 vehicles:
# Linear search: 4483.028 microseconds
# Hash table: 0.14 microseconds

# Linear search becomes slower as the number of records increases
# because it may need to examine each record one by one.

# Hash table lookup remains very fast because dictionaries use
# hashing to locate records directly on average.

# Therefore, a hash table is more suitable for emergency vehicle
# lookup systems where fast retrieval is important.
