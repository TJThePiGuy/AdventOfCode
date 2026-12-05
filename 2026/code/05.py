from aocd.models import Puzzle
from itertools import product

puzzle = Puzzle(year=2026, day=5)
data = puzzle.input_data


def part_a():
    rules = [rule[1:-1] for rule in data.split(' ')]
    reachable = set()
    reachable.add(0)
    to_check = reachable.copy()
    for _ in range(3):
        next_check = set()
        for rule, num in product(rules, to_check):
            if rule == 'oct':
                next_num = int(oct(num)[2:])
            elif rule == 'bksp':
                if num > 9:
                    next_num = int(str(num)[:-1])
                else:
                    next_num = 0
            elif rule[0] == "*":
                next_num = num * int(rule[1:])
            elif rule[0] == "/":
                next_num = num // int(rule[1:])
            elif rule[1:3] == "->":
                next_num = int(str(num).replace(rule[0], rule[3]))
            elif num == 0:
                next_num = int(rule)
            else:
                next_num = int(str(num) + rule)
            if next_num not in reachable:
                reachable.add(next_num)
                next_check.add(next_num)
        to_check = next_check.copy()
    ans = sum(reachable)
    print(ans)
    puzzle.answer_a = ans


def part_b():
    rules = [rule[1:-1] for rule in data.split(' ')]
    reachable = set()
    reachable.add(0)
    to_check = reachable.copy()
    while len(to_check) > 0:
        next_check = set()
        for rule, num in product(rules, to_check):
            if rule == 'oct':
                next_num = int(oct(num)[2:])
            elif rule == 'bksp':
                if num > 9:
                    next_num = int(str(num)[:-1])
                else:
                    next_num = 0
            elif rule[0] == "*":
                next_num = num * int(rule[1:])
            elif rule[0] == "/":
                next_num = num // int(rule[1:])
            elif rule[1:3] == "->":
                next_num = int(str(num).replace(rule[0], rule[3]))
            elif num == 0:
                next_num = int(rule)
            else:
                next_num = int(str(num) + rule)
            if next_num not in reachable and next_num < 10_000:
                reachable.add(next_num)
                next_check.add(next_num)

        to_check = next_check.copy()
    ans = sum(reachable)
    print(ans)
    puzzle.answer_b = ans


part_a()
part_b()
