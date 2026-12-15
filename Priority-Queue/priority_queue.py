QUESTION 2.1 - SAFEROUTE PRIORITY QUEUE

# Import libraries
import heapq
from itertools import count

# Create an empty priority queue
incident_queue = []

# Track the order in which incidents arrive
arrival_counter = count()

# Define incident priorities
priority_levels = {
    "critical": 0,
    "routine": 1
}

print("SafeRoute Priority Queue is ready!")
# STEP 2 - Function to add incidents to SafeRoute

def add_incident(incident_id, description, severity):

    # Check if severity is valid
    if not isinstance(severity, str) or severity.lower() not in priority_levels:
        print("Error: Invalid severity. Use Critical or Routine.")
        return

    # Convert severity to lowercase
    severity = severity.lower()

    # Get the priority number
    priority = priority_levels[severity]

    # Record the order in which the incident arrived
    arrival_order = next(arrival_counter)

    # Store incident information
    incident = {
        "incident_id": incident_id,
        "description": description,
        "severity": severity.capitalize()
    }

    # Add the incident to the priority queue
    heapq.heappush(
        incident_queue,
        (priority, arrival_order, incident)
    )

    print(f"Received: {incident_id} - {description} ({severity.capitalize()})")


print("Incident intake function created successfully!")
# Add four emergency incidents

add_incident("INC001", "Noise complaint", "Routine")
add_incident("INC002", "Cardiac arrest", "Critical")
add_incident("INC003", "Minor accident", "Routine")
add_incident("INC004", "Structure fire", "Critical")

print("Total incidents:", len(incident_queue))
# STEP 4 - Dispatch emergency incidents

print("=== SAFEROUTE DISPATCH ORDER ===")

while incident_queue:
    priority, arrival, incident = heapq.heappop(incident_queue)

    print(incident["incident_id"], "-",
          incident["description"], "-",
          incident["severity"])
