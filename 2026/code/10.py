from aocd.models import Puzzle
from queue import PriorityQueue

puzzle = Puzzle(year=2026, day=10)
data = puzzle.input_data
mazes = data.split('\n\n')


def part_a():
    running_prod = 1

    for maze in mazes:
        robotStarts = set()
        goals = set()
        walls = set()
        for y, line in enumerate(maze.split('\n')):
            for x, chr in enumerate(line):
                if chr == "#":
                    walls.add((x, y))
                elif chr == "@":
                    robotStarts.add((x, y))
                elif chr == "S":
                    goals.add((x, y))

        counter = 0
        for (sx, sy) in robotStarts:
            visited = set()
            q = PriorityQueue()
            q.put((0, (sx, sy)))
            while not q.empty():
                dist, (x, y) = q.get()
                if (x, y) in goals:
                    break
                visited.add((x, y))
                for (dx, dy) in [(-1, 0), (1, 0), (0, 1), (0, -1)]:
                    if (x+dx, y+dy) in walls or (x+dx, y+dy) in visited:
                        continue
                    q.put((dist+1, (x+dx, y+dy)))
            counter += dist
        running_prod *= counter
    print(running_prod)
    puzzle.answer_a = running_prod


def part_b():

    running_prod = 1
    n = 0
    for maze in mazes:
        robotStarts = set()
        goals = set()
        walls = set()
        H = len(maze.split('\n'))
        W = len(maze.split('\n')[0])

        for y, line in enumerate(maze.split('\n')):
            for x, chr in enumerate(line):
                if chr == "#":
                    walls.add((x, y))
                elif chr == "@":
                    robotStarts.add((x, y))
                elif chr == "S":
                    goals.add((x, y))
        maxY = len(maze.split('\n'))

        goals = tuple(sorted(goals))
        q = PriorityQueue()
        start = tuple(sorted(robotStarts))
        q.put((0, start))
        shortestPath = dict()
        shortestPath[start] = ""
        costSoFar = dict()
        costSoFar[start] = 0

        dir_dict = {(-1, 0): "L", (1, 0): "R", (0, 1): "D", (0, -1): "U"}
        # rev_dir_dict = {"L":(-1,0),"R":(1,0),"D":(0,1),"U":(0,-1)}
        # counter = 0
        while not q.empty():
            _, curr = q.get()

            if all((x, y) in goals for (x, y) in curr):
                break

            for (dx, dy) in [(-1, 0), (1, 0), (0, 1), (0, -1)]:

                nextPos = []
                for (x, y) in curr:
                    if (x+dx, y+dy) not in walls:
                        x += dx
                        y += dy
                    nextPos.append((x, y))
                next = tuple(nextPos)

                newCost = costSoFar[curr] + 1
                if next not in costSoFar or newCost < costSoFar[next]:
                    costSoFar[next] = newCost
                    prio = newCost + max(abs(gx-x)+abs(gy-y)
                                         for (x, y), (gx, gy) in zip(next, goals))
                    q.put((prio, next))
                    shortestPath[next] = shortestPath[curr] + \
                        dir_dict[(dx, dy)]
            # counter += 1
            # if (counter%100000 == 0):
            #     d, c = q.get()
            #     print(counter, q.qsize(), d)
            #     q.put((d,c))
        running_prod *= costSoFar[curr]
        # print(costSoFar[curr], shortestPath[curr])

    print(running_prod)
    puzzle.answer_b = running_prod


part_a()
part_b()
