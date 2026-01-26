import sys, heapq
from functools import cache
import numpy as np
from scipy.optimize import minimize, linprog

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

def solve2(line):
  min_found = 1e6
  b = get_jolt(line)
  A = get_A(line)
  bounds = [ (0, None) for _ in range(len(A[0])) ]
  c = [1] * len(A[0])
  def get_sol(bounds, n_try):
    res = linprog(c, A_eq=A, b_eq=b, bounds=bounds)
    if not res.success: return (sum(b), n_try, [], bounds)
    return (res.fun, n_try, res.x, bounds)
  def is_valid(x):
    return sum(np.abs(x - np.round(x)))<1e-6
  pq = []
  heapq.heappush(pq, get_sol(bounds, 0))
  min_val = sum(b)
  min_x = []
  n_try = 0
  while pq and n_try<1000:
    n_try += 1
    val, tie, x, bounds = heapq.heappop(pq)
    if val>=min_val: continue
    if is_valid(x):
      min_val = val
      min_x = np.round(x).astype(int)
      continue

    for i,xi in enumerate(x):
      if abs(xi - np.round(xi)) > 1e-6:
        bup = np.array(bounds)
        bup[i] = (np.ceil(xi), bup[i][1])
        bdn = np.array(bounds)
        bdn[i] = (bdn[i][0], np.floor(xi))
        sup = get_sol(bup, n_try)
        sdn = get_sol(bdn, n_try+0.5)
        if sup[0]<min_val: heapq.heappush(pq, sup)
        if sdn[0]<min_val: heapq.heappush(pq, sdn)
        break

  return int(np.round(min_val))

#==============================================================================

def part1():
  print('part 1:', sum(solve(d) for d in data))

#==============================================================================

def part2():
  print('part 2:', sum(solve2(d) for d in data))

#==============================================================================

part1()
part2()
