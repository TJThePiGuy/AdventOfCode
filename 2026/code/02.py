from aocd.models import Puzzle
import collections as col

puzzle = Puzzle(year=2026, day=2)
data = puzzle.input_data

def part_a():
    chars = 'roygbv'
    charmap = dict()
    for i in range(6):
        charmap[chars[i]] = i

    curr_char = 'r'
    pos = 0

    for char in data:
        dx = (charmap[char] - charmap[curr_char]) % 6
        if dx == 0:
            dx = 6
        pos += dx
        curr_char = char
        
    print(pos)
    puzzle.answer_a = pos
        

def part_b():
    char_count = col.defaultdict(int)
    for char in data:
        char_count[char] += 1
    ans = 6*sum(char_count.values())-len(char_count)
    print(ans)
    puzzle.answer_b = ans

part_a()
part_b()