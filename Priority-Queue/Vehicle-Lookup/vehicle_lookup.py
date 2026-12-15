# Store emergency vehicle records
vehicles = {
    "AMB101": {"type": "Ambulance", "status": "Available", "crew": "Paramedics A and B"},
    "FIRE202": {"type": "Fire Truck", "status": "Dispatched", "crew": "Fire Crew C"},
    "TRAF303": {"type": "Traffic Unit", "status": "Available", "crew": "Officer D"}
}

print("Total vehicles registered:", len(vehicles))
# Search for a vehicle using its fleet number

fleet_number = "FIRE202"

vehicle = vehicles.get(fleet_number)

print("Fleet Number:", fleet_number)
print("Vehicle Type:", vehicle["type"])
print("Status:", vehicle["status"])
print("Assigned Crew:", vehicle["crew"])
