import collections

from parsers.input_parser import InputParser

test_mode = False

parser = InputParser(test_mode)
parser.parse()

input_numbers = [int(item) for item in parser.get_input_lines()]

most_common = collections.Counter(input_numbers).most_common(3)

print(most_common)

print(most_common[0][0] * most_common[1][0] * most_common[2][0])

