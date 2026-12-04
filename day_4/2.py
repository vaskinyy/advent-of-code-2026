from parsers.input_parser import InputParser

test_mode = False

parser = InputParser(test_mode)
parser.parse()

lines = parser.get_input_lines()

lines = ''.join(lines)

list_of_splits = []

for _ in range(1):
    line = lines
    current_len = -1
    for chunk_len in range(1, len(line) + 1):
        current_len = chunk_len
        if chunk_len == len(line):
            current_len = chunk_len
            break

        chunks = [line[i:i + chunk_len] for i in range(0, len(line), chunk_len)]

        last_chunk = chunks[-1]
        if len(last_chunk) < len(chunks[0]):
            last_chunk = last_chunk + ('?' * (len(chunks[0]) - len(last_chunk)))
            chunks[-1] = last_chunk

        chunks_sets = set(chunks)

        if len(chunks_sets) == 1:
            current_len = chunk_len
            break

        mask_chunk = '?' * len(chunks[0])

        cannot_split = False
        for item in chunks:
            if cannot_split:
                continue
            for i, el in enumerate(item):
                if el == '?':
                    continue
                elif mask_chunk[i] == '?':
                    mask_chunk = mask_chunk[:i] + el + mask_chunk[i + 1:]
                elif mask_chunk[i] != el:
                    cannot_split = True
                    break
        if cannot_split == False:
            current_len = chunk_len
            break
    if current_len == -1:
        print("Invariant")
    list_of_splits.append(current_len)


print(list_of_splits)
print(sum(list_of_splits))
