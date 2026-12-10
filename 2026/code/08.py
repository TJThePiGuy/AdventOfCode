from aocd.models import Puzzle
from math import sqrt, ceil

puzzle = Puzzle(year=2026, day=8)
data = puzzle.input_data


def part_a():
    seed, start, length = [L.split(' ')[-1] for L in data.split('\n')]

    # def get_char(charNum):
    #     offset = charNum - len(seed)
    #     if offset <= 0:
    #         return seed[charNum-1]
    #     nr = ceil((-1+sqrt(1+8*offset))/2)
    #     max_fold = nr*(nr+1)//2
    #     new_char_num = max_fold - offset + nr
    #     return get_char(new_char_num)

    start = int(start)
    length = int(length)
    idx = 0
    while len(seed) < start + length:
        seed = seed + seed[idx:(2*idx+1)][::-1]
        idx += 1
    ans = seed[start-1:start+length-1]
    print(ans)
    # puzzle.answer_a = ans


def part_b():

    seed, start, length = [L.split(' ')[-1] for L in data.split('\n')]

    def get_char(charNum):
        offset = charNum - len(seed)
        if offset <= 0:
            return seed[charNum-1]
        nr = ceil((-1+sqrt(1+8*offset))/2)
        max_fold = nr*(nr+1)//2
        new_char_num = max_fold - offset + nr
        return get_char(new_char_num)

    start = int(start) + 100000000000000
    length = int(length)

    ans = ''
    for n in range(start, start+length):
        ans = ans + get_char(n)
    print(ans)

    puzzle.answer_b = ans


part_a()
part_b()
