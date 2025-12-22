import sys, heapq
from functools import cache
import numpy as np
from scipy.optimize import minimize

filename = "input.txt"
if len(sys.argv)>1: filename = sys.argv[1]

with open(filename) as file:
  data = [ line.rstrip() for line in file]

def get_b(line):
  b = line.split()[0][1:-1]
  b = [ int(c=='#') for c in b ]
  return np.array(b)

def get_jolt(line):
  j = line.split()[-1][1:-1].split(',')
  j = [ int(c) for c in j ]
  return np.array(j)

def get_A(line):
  n = len(get_b(line))
  buttons = line.split()[1:-1]
  A = []
  for b in buttons:
    r = [0] * n
    for k in b[1:-1].split(','):
      r[int(k)] = 1
    A.append(r)
  return np.transpose(A)

def solve(line):
  b = get_b(line)
  A = get_A(line)
  n = len(A[0])
  min_press = n
  for i in range(2**n):
    bits = np.array([int(bit) for bit in f"{i:0{n}b}"])
    if np.sum(((A @ bits) % 2) ^ b)==0:
      min_press = min(sum(bits), min_press)
  return min_press

min_found = 1e6

def solve2(line):
  global min_found
  min_found = 1e6
  b = get_jolt(line)
  A = np.transpose(get_A(line))
  n = len(b)
  print(line)
  steps = 0
  goal = tuple([0]*n)
  visited = {tuple(b): steps}
  def min_length(x):
    sol = np.linalg.lstsq(np.transpose(A), x[0], rcond=None)[0]
    return x[1] + np.sum(sol**2)
    return x[1] + max(x[0])
  pq = []
  #max_steps = 0
  for item in visited.items():
    heapq.heappush(pq, (min_length(item), item))
  while goal not in visited and steps<1e6:
    _, here = heapq.heappop(pq)
    #print(here)
    for a in A:
      t = tuple(np.array(here[0]) - a)
      if min(t)<0: continue
      if t in visited: continue
      visited[t] = here[1] + 1
      item = (t, visited[t])
      #if item[1]>max_steps:
      #  print(item)
      #  max_steps = item[1]
      heapq.heappush(pq, (min_length(item), item))
    steps += 1
    #print(f'Heap length: {len(pq)}')
  print(f'Visited {len(visited)} places')
  return visited.get(goal)

for d in data: print(solve2(d))
exit()

#==============================================================================

def part1():
  print('part 1:', sum(solve(d) for d in data))

#==============================================================================

def part2():
  print('part 2:', sum(solve2(d) for d in data))

#==============================================================================

part1()
part2()
