from aocd.models import Puzzle
from collections import defaultdict
import numpy as np
from sympy import Matrix

puzzle = Puzzle(year = 2026, day = 7)
data = puzzle.input_data

def part_a():

    rules = dict()
    pos_dict = dict()
    prereqs = dict()

    unfound = set()

    for line in data.split('\n'):
        L = line.split(' ')
        goal = L[0]
        if len(L) == 4:
            x,y = [int(i) for i in L[-1].split(',')]
            pos_dict[goal] = (x,y)
        elif len(L) == 5:
            dx,dy = [int(i) for i in L[2].split(',')]
            rules[goal] = (L[-1],dx,dy)
            prereqs[goal] = [L[-1]]
            unfound.add(goal)
        else:
            rules[goal] = (L[-3],L[-1])
            prereqs[goal] = [L[-3],L[-1]]
            unfound.add(goal)

    while "SHOVEL" not in pos_dict:
        to_remove = set()
        for goal in unfound:
            if any( not(i in pos_dict) for i in prereqs[goal]):
                continue
            rule = rules[goal]
            if len(rule) == 3:
                other, dx, dy = rule
                ox, oy = pos_dict[other]
                x = ox+dx
                y = oy+dy
            else:
                n1, n2 = rule
                x1, y1 = pos_dict[n1]
                x2, y2 = pos_dict[n2]
                x = (x1+x2)//2
                y = (y1+y2)//2

            pos_dict[goal] = (x,y)
            to_remove.add(goal)
        unfound.difference_update(to_remove)
    x,y = pos_dict['SHOVEL']
    print(x,y)
    puzzle.answer_a = str(x)+','+str(y)

def better_part_b():
    nodemap = dict()
    idx = 0
    datarows = data.split('\n')

    nrow = len(datarows)

    for line in datarows:
        L = line.split(' ')
        goal = L[0]
        if goal not in nodemap:
            nodemap[goal] = idx
            idx += 1
        if len(L) == 5:
            pre = L[-1]
            if pre not in nodemap:
                nodemap[pre] = idx
                idx += 1
        elif len(L) == 6:
            pre1, pre2 = L[-3],L[-1]
            
            if pre1 not in nodemap:
                nodemap[pre1] = idx
                idx += 1
            if pre2 not in nodemap:
                nodemap[pre2] = idx
                idx += 1

    A = np.zeros(shape = (nrow, idx+2))
    
    for row,line in enumerate(datarows):
        L = line.split(' ')
        goal = L[0]
        goalidx = nodemap[goal]
        if len(L) == 4:
            A[row, goalidx] = 1
            x,y = [int(i) for i in L[-1].split(',')]
            A[row, idx] = x
            A[row, idx+1] = y

        elif len(L) == 5:
            pre = L[-1]
            preidx = nodemap[pre]
            x,y = [int(i) for i in L[2].split(',')]
            A[row, goalidx] = 1
            A[row, preidx] = -1
            A[row, idx] = x
            A[row, idx+1] = y
        else:
            pre1, pre2 = L[-3],L[-1]
            pre1dx = nodemap[pre1]
            pre2dx = nodemap[pre2]
            A[row, goalidx] = -2
            A[row, pre1dx] = 1
            A[row, pre2dx] = 1

    A[:,[0,nodemap['X']]] = A[:,[nodemap['X'],0]]

    print("mat created")
    newMat = Matrix(A)

    print("rref started")
    rref = newMat.rref()[0]
    print("rref ended")
    smallMat = np.array(rref)


    print(smallMat[0,np.nonzero(smallMat[0,:])])

    x = int(smallMat[0,np.nonzero(smallMat[0,:])][0,1])
    y = int(smallMat[0,np.nonzero(smallMat[0,:])][0,2])
    ans = str(x) + "," + str(y)
    print(ans)
    puzzle.answer_b = ans


part_a()
better_part_b()