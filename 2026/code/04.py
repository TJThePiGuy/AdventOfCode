from aocd.models import Puzzle

puzzle = Puzzle(year=2026, day=4)
data = puzzle.input_data


def part_a():
    insts = 0
    for line in data.split('\n'):
        for possibleLen in range(1, len(line)+1):
            works = True
            itemMap = dict()
            for idx, chr in enumerate(line):
                if chr == "?":
                    continue
                if (idx % possibleLen) not in itemMap:
                    itemMap[idx % possibleLen] = chr
                if itemMap[idx % possibleLen] != chr:
                    works = False
                    break
            if works:
                insts += possibleLen
                break
    print(insts)
    puzzle.answer_a = insts


def part_b():
    real_data = ''.join(data.split('\n'))
    for possibleLen in range(1, len(real_data) + 1):
        works = True
        for idx in range(possibleLen):
            chrSet = set()
            for pos in range(idx, len(real_data), possibleLen):
                if real_data[pos] == '?':
                    continue
                chrSet.add(real_data[pos])
            if len(chrSet) > 1:
                works = False
                break
        if works:
            break
    print(possibleLen)
    puzzle.answer_b = possibleLen


def alt_part_b():

    real_data = ''.join(data.split('\n'))
    for possibleLen in range(1, len(real_data)+1):
        works = True
        itemMap = dict()
        for idx, chr in enumerate(real_data):
            if chr == "?":
                continue
            if (idx % possibleLen) not in itemMap:
                itemMap[idx % possibleLen] = chr
            if itemMap[idx % possibleLen] != chr:
                works = False
                break
        if works:
            break
    print(possibleLen)
    puzzle.answer_b = possibleLen


part_a()
part_b()
alt_part_b()
