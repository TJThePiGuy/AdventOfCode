from aocd.models import Puzzle
from collections import defaultdict

puzzle = Puzzle(year = 2026, day = 1)
data = puzzle.input_data

def part_a():
    counts = defaultdict(int)
    for num in data.split('\n'):
        counts[int(num)] += 1
    items = list(counts.items())
    keys = sorted(items, key = lambda j:j[1], reverse=True)
    ans = keys[0][0]*keys[1][0]*keys[2][0]
    print(ans)
    puzzle.answer_a = ans


def part_b():
    counts = defaultdict(int)
    for num in data.split('\n'):
        counts[int(num)] += 1
    items = list(counts.items())
    keys = sorted(items, key = lambda j:j[1])
    ans = keys[0][0]*keys[1][0]*keys[2][0]
    print(ans)
    puzzle.answer_b = ans
part_a()
part_b()