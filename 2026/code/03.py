from aocd.models import Puzzle
from itertools import combinations
from collections import defaultdict

puzzle = Puzzle(year=2026, day=3)
data = puzzle.input_data


def part_a():
    xpos: dict[int, set[int]] = defaultdict(set)
    for y, line in enumerate(data.split('\n')):
        for x, char in enumerate(line):
            if char == "#":
                xpos[y].add(x)
    squares = 0

    for y1 in xpos.keys():

        for x1, x2 in combinations(xpos[y1], 2):
            dx = abs(x2 - x1)
            if y1 + dx in xpos and x1 in xpos[y1 + dx] and x2 in xpos[y1 + dx]:
                squares += 1
    print(squares)
    puzzle.answer_a = squares


def part_b():
    spots = set()
    for y, line in enumerate(data.split('\n')):
        for x, char in enumerate(line):
            if char == "#":
                spots.add((x, y))
    squares = 0
    for (x1, y1), (x2, y2) in combinations(sorted(spots), 2):
        if y1 > y2:
            x1, y1, x2, y2 = x2, y2, x1, y1
        dx = x2 - x1
        dy = y2 - y1
        if (x1 - dy, y1 + dx) in spots and (x2-dy, y2 + dx) in spots:
            squares += 1
    print(squares//2)
    puzzle.answer_b = squares//2


part_a()
part_b()
