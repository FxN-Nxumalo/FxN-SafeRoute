 Test 1 - Handle an empty priority queue

def dispatch_incident():
    if not incident_queue:
        print("No incidents waiting to dispatch.")
        return None

    return heapq.heappop(incident_queue)[2]

# Test with an empty queue
incident_queue.clear()
dispatch_incident()
# Test 2 - Handle a missing vehicle

fleet_number = "AMB999"
vehicle = vehicles.get(fleet_number)

if vehicle is None:
    print("Error: Vehicle not found.")
else:
    print(vehicle)
  # Test 3 - Handle invalid and missing severity

print("Testing invalid severity:")
add_incident("INC005", "Car accident", "Urgent")

print("\nTesting missing severity:")
add_incident("INC006", "Structure fire", None)
