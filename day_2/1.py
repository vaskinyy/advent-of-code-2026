from parsers.input_parser import InputParser

test_mode = False

parser = InputParser(test_mode)
parser.parse()

program = parser.get_input_lines()[0]

print(program)

def generate_waypoints(prev_waypoint):
    colors = ['r', 'o', 'y', 'g', 'b', 'v']
    index = (colors.index(prev_waypoint) + 1) % len(colors)
    while True:
        yield colors[index]
        index += 1
        if index == len(colors):
            index = 0


distance = 0

prev_waypoint = 'r'

for next_waypoint in program:
    for color in generate_waypoints(prev_waypoint):
        distance += 1
        prev_waypoint = color
        if color == next_waypoint:
            break
print(distance)