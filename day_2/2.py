from collections import defaultdict

from parsers.input_parser import InputParser

test_mode = False

parser = InputParser(test_mode)
parser.parse()

program = parser.get_input_lines()[0]

print(program)

def get_waypoints_distance(current_waypoint):
    colors = ['r', 'o', 'y', 'g', 'b', 'v']
    index = (colors.index(current_waypoint) + 1) % len(colors)
    waypoint_distances = []
    distance = 1
    for _ in range(len(colors)):
        waypoint_distances.append((colors[index], distance))
        distance += 1
        index = (index + 1) % len(colors)
    return reversed(waypoint_distances)

total_distance = 0
curr_waypoint = 'r'

counters = defaultdict(int)
for item in program:
    counters[item] += 1

while True:
    found = False
    for next_item, next_distance in get_waypoints_distance(curr_waypoint):
        if counters[next_item] > 0:
            counters[next_item] -= 1
            found = True
            total_distance += next_distance
            curr_waypoint = next_item
            break
    if not found:
        break

print(total_distance)