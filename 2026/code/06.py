from aocd.models import Puzzle
from collections import defaultdict
from itertools import combinations, product

puzzle = Puzzle(year=2026, day=6)
data = puzzle.input_data


def part_a():
    connections = defaultdict(set)
    nodes = set()
    for line in data.split('\n'):
        source = line.split('-')[0]
        nodes.add(source)
        for targets in line.split('-')[1].split(','):
            connections[source].add(targets)
            connections[targets].add(source)
            nodes.add(targets)

    infected = set()

    for node in nodes:
        if len(connections[node]) == 2:
            infected.add(node)

    uninfected = nodes.difference(infected)

    while len(uninfected) > 1:
        to_infect = set()
        for node in infected:
            to_infect.update(connections[node])
        infected.update(to_infect)
        uninfected.difference_update(to_infect)
    ans = uninfected.pop()
    puzzle.answer_a = ans
    print(ans)


def part_b():
    connections = defaultdict(set)
    nodes = set()

    for line in data.split('\n'):
        source = int(line.split('-')[0])
        nodes.add(source)
        for targets in [int(i) for i in line.split('-')[1].split(',')]:
            connections[source].add(targets)
            connections[targets].add(source)
            nodes.add(targets)

    opposite_pairs = defaultdict(str)

    for node in nodes:
        for t1, t2 in combinations(connections[node], 2):
            if len(connections[t1].intersection(connections[t2])) == 1:
                opposite_pairs[(node, t1)] = t2
                opposite_pairs[(node, t2)] = t1

    one_ups = []
    pos_dirs = []

    for t in connections[1]:
        if len(one_ups) < 1 or opposite_pairs[(1, t)] == one_ups[-1]:
            one_ups.append(t)
        if len(pos_dirs) < 1 or opposite_pairs[(1, t)] not in pos_dirs:
            pos_dirs.append(t)

    pos_dict = dict()
    pos_dict[1] = (0, 0)
    for t in connections[1]:
        x, y = (-1, 0)
        if t in one_ups:
            x, y = (0, -1)
        if t in pos_dirs:
            x *= -1
            y *= -1
        pos_dict[t] = (x, y)

    found_spots = set([(0, 0), (0, 1), (1, 0), (-1, 0), (0, -1)])

    prev_layer = set()
    prev_layer.add(1)

    visited = prev_layer.copy()
    curr_layer = connections[1].copy()

    while len(curr_layer) > 0:
        next_layer = set()
        for currnode, prevnode in product(curr_layer, prev_layer):
            if (currnode, prevnode) not in opposite_pairs:
                continue
            nextnode = opposite_pairs[currnode, prevnode]

            if nextnode in visited:
                continue

            currx, curry = pos_dict[currnode]
            prevx, prevy = pos_dict[prevnode]

            nextx = currx + (currx - prevx)
            nexty = curry + (curry - prevy)

            next_layer.add(nextnode)
            found_spots.add((nextx, nexty))
            pos_dict[nextnode] = (nextx, nexty)
            visited.add(nextnode)

        for n1, n2 in combinations(curr_layer, 2):

            if len(connections[n1].intersection(connections[n2])) < 2:
                continue

            nextnode = connections[n1].intersection(
                connections[n2]).difference(prev_layer).pop()

            if nextnode in visited:
                continue

            n1x, n1y = pos_dict[n1]
            n2x, n2y = pos_dict[n2]

            nextx, nexty = n1x, n2y

            if (nextx, nexty) in found_spots:
                nextx, nexty = n2x, n1y

            visited.add(nextnode)
            found_spots.add((nextx, nexty))
            next_layer.add(nextnode)
            pos_dict[nextnode] = (nextx, nexty)

        prev_layer = curr_layer.copy()
        curr_layer = next_layer.copy()

    pos2x, pos2y = pos_dict[2]
    posgx, posgy = pos_dict[2026]

    if abs(pos2x) != (47-29):
        pos2x, pos2y = pos2y, pos2x
        posgx, posgy = posgy, posgx

    if pos2x != (29-47):
        pos2x = -pos2x
        posgx = -posgx

    if pos2y != (59-30):
        pos2y = -pos2y
        posgy = -posgy

    ans = str(posgx + 47)+","+str(posgy + 30)
    print(ans)
    puzzle.answer_b = ans


part_a()
part_b()
