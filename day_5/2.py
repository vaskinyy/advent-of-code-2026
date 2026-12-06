from collections import deque

from parsers.input_parser import InputParser

test_mode = False

parser = InputParser(test_mode)
parser.parse()

lines = parser.get_input_lines()[0]

elements = lines.split(' ')

print(elements)

operations = []

for element in elements:
    if '*' in element:
        operations.append(('*', element[2:-1]))
    elif '/' in element:
        operations.append(('/', element[2:-1]))
    elif '->' in element:
        operations.append(('->', element[1:2], element[4:5]))
    elif 'oct' in element:
        operations.append(('oct', ))
    elif 'bksp' in element:
        operations.append(('bksp', ))
    else:
        operations.append(('num', element[1:-1]))

def apply(displayed_value, operation):
    title = operation[0]

    current_value = displayed_value
    if title == "num":
        item =  operation[1]
        if displayed_value == '0':
            current_value = item
        else:
            current_value = displayed_value + item
    elif title == '*':
        item = operation[1]
        current_value = str(int(displayed_value) * int(item))
    elif title == '/':
        item = operation[1]
        current_value = str(int(displayed_value) // int(item))
    elif title == '->':
        item = operation[1]
        item2 = operation[2]
        current_value = str(int(displayed_value.replace(item, item2)))
    elif title == 'oct':
        current_value = format(int(displayed_value), 'o')
    elif title == 'bksp':
        if len(displayed_value) == 1:
            current_value = '0'
        else:
            current_value = displayed_value[:-1]
    if len(current_value) > 4:
        current_value = displayed_value
    return current_value

seen_numbers = set()

queue = deque(['0'])

while queue:
    cur_display_value = queue.popleft()
    for operation in operations:
        display_value = apply(cur_display_value, operation)
        if int(display_value) in seen_numbers:
            continue
        seen_numbers.add(int(display_value))
        queue.append(display_value)


# print(seen_numbers)
# print(sorted(seen_numbers))
print(sum(seen_numbers))
# print(operations)