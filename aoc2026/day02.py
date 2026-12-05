def parse_input(raw: str):
    return raw.strip()

def part1(data: str):
    # path = "roygbv" repeating
    distance = 0
    waypoints = "roygbv"
    travel_index = 0
    current_index = 0

    for travel_to_waypoint in data:
        travel_index = waypoints.index(travel_to_waypoint)

        if travel_index == current_index: # wrap around
            distance += len(waypoints)
        elif travel_index >= current_index:
            distance += travel_index - current_index
            current_index = travel_index
        else: # wrap around
            distance += travel_index - current_index + len(waypoints)
            current_index = travel_index

    return distance

def part2(data: str):
    occurances = {}
    for waypoint in data:
        if waypoint not in occurances:
            occurances[waypoint] = 1
        else:
            occurances[waypoint] += 1

    distance = 0
    waypoints = "roygbv"
    #roygbv|roygbv|roygbv
    current_waypoint = "r"
    for _ in waypoints:
        furthest_waypoint = None
        for look_back in range (0, len(waypoints)):
            furthest_waypoint = waypoints[waypoints.find(current_waypoint) - look_back]
            if furthest_waypoint in occurances:
                break


        # initial separation + (occurances - 1) * 6 (wrap around)
        separation = abs(waypoints.find(furthest_waypoint) - waypoints.find(current_waypoint))
        reminding_occurances = ((occurances[furthest_waypoint] - 1) * len(waypoints))
        if separation == 0: # wrap around on the same spot
            separation = 6
        elif waypoints.find(furthest_waypoint) < waypoints.find(current_waypoint): # wrap around
            separation = 6 - separation

        distance += separation + reminding_occurances
        occurances.pop(furthest_waypoint)
        current_waypoint = furthest_waypoint

        if len(occurances.keys()) == 0:
            break

    return distance
