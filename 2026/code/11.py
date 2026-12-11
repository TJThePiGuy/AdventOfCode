from aocd.models import Puzzle

puzzle = Puzzle(year=2026, day=11)
data = puzzle.input_data


def part_a():
    acc = 2026

    def get_num(char, A):
        if char == "acc":
            return A
        return int(char)
    
    def check_cond(p1, cmp, p2, num):
        if cmp == "<":
            return get_num(p1, num) < get_num(p2, num)
        return get_num(p1, num) > get_num(p2, num)

    for line in data.split('\n'):
        split_chars = line.split(' ')
        if len(split_chars) > 5:
            p1, cmp, p2 = split_chars[-3:]
            if not check_cond(p1, cmp, p2, acc):
                continue
        p1 = split_chars[2]
        op = split_chars[3]
        p2 = split_chars[4]
        acc = get_num(p1, acc) + get_num(p2,acc) if op == "+" else get_num(p1, acc) - get_num(p2, acc)
    print(acc)
    puzzle.answer_a = acc


def part_b():

    def get_num(char, A):
        if char == "acc":
            return A
        return int(char)

    def check_cond(p1, cmp, p2, num):
        if cmp == "<":
            return get_num(p1, num) < get_num(p2, num)
        return get_num(p1, num) > get_num(p2, num)

    newRules = data.split('\n')[::-1]

    current_ranges = set()
    current_ranges.add((2026, 2026))

    N = len(newRules)

    for n, line in enumerate(newRules):
        next_ranges = set()
        split_chars = line.split(' ')
        p1 = split_chars[2]
        op = split_chars[3]
        p2 = split_chars[4]
        for prevl, prevr in current_ranges:
            nextl, nextr = 0, 0

            if p1 == "acc":
                nextl = prevl - int(p2) if op == "+" else prevl + int(p2)
                nextr = prevr - int(p2) if op == "+" else prevr + int(p2)

            else:
                nextl = int(p1)-prevr
                nextr = int(p1)-prevl

            if len(split_chars) > 5:
                c1, cmp, c2 = split_chars[-3:]

                nextlworks = check_cond(c1, cmp, c2, nextl)
                nextrworks = check_cond(c1, cmp, c2, nextr)

                if nextlworks == nextrworks:
                    if nextlworks:
                        next_ranges.add((nextl, nextr))
                else:
                    split = int(c1) if c2 == "acc" else int(c2)
                    if check_cond(c1, cmp, c2, split+1):
                        nextl = split+1
                    else:
                        nextr = split-1
                    next_ranges.add((nextl, nextr))

                prevlworks = check_cond(c1, cmp, c2, prevl)
                prevrworks = check_cond(c1, cmp, c2, prevr)

                if prevlworks == prevrworks:
                    if not prevlworks:
                        next_ranges.add((prevl, prevr))
                else:
                    split = int(c1) if c2 == "acc" else int(c2)
                    if prevlworks:
                        prevl = split
                    else:
                        prevr = split
                    next_ranges.add((prevl, prevr))
            else:
                next_ranges.add((nextl, nextr))
        current_ranges = set()
        sorted_ranges = sorted(next_ranges)
        (L, R) = sorted_ranges.pop(0)
        for (testL, testR) in sorted_ranges:
            if testL - R < 2:
                R = testR
            else:
                current_ranges.add((L, R))
                (L, R) = (testL, testR)
        current_ranges.add((L, R))
    count = sum(R-L+1 for (L, R) in current_ranges)
    print(count)
    puzzle.answer_b = count


part_a()
part_b()
