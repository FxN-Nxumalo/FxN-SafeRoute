# Test 1 - Critical incident priority

incident_queue.clear()

add_incident("T01", "Noise complaint", "Routine")
add_incident("T02", "Cardiac arrest", "Critical")

expected = "T02"
actual = dispatch_incident()["incident_id"]

print("Expected:", expected)
print("Actual:", actual)
print("Result:", "PASS" if actual == expected else "FAIL")
# Test 2 - FIFO order for routine incidents

incident_queue.clear()

add_incident("T03", "Noise complaint", "Routine")
add_incident("T04", "Minor accident", "Routine")

expected = ["T03", "T04"]

actual = [
    dispatch_incident()["incident_id"],
    dispatch_incident()["incident_id"]
]

print("Expected:", expected)
print("Actual:", actual)
print("Result:", "PASS" if actual == expected else "FAIL")
# Test 3 - Vehicle lookup

expected = "Dispatched"
actual = vehicles["FIRE202"]["status"]

print("Expected:", expected)
print("Actual:", actual)
print("Result:", "PASS" if actual == expected else "FAIL")
# Test 4 - Empty queue

incident_queue.clear()

expected = None
actual = dispatch_incident()

print("Expected:", expected)
print("Actual:", actual)
print("Result:", "PASS" if actual == expected else "FAIL")
# Test 5 - Invalid severity

incident_queue.clear()

expected = 0

add_incident("T05", "Car accident", "Urgent")

actual = len(incident_queue)

print("Expected queue size:", expected)
print("Actual queue size:", actual)
print("Result:", "PASS" if actual == expected else "FAIL")
