import sys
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
  A = get_A(line)
  n = len(A[0])
  print(line)
  def find_sol(j, u):
    global min_found
    maxj = max(j)
    sumu = sum(u)
    if maxj+sumu>=min_found: return
    if maxj==0:
      min_found = sumu
      print(u + [0]*(n-len(u)), min_found)
      return
    ak = A[:,len(u)]
    maxk = min( j[i] for i in range(len(j)) if ak[i] )
    if len(u)==n-1:
      if tuple(maxk*ak)!=j: return
      min_found = maxk + sumu
      print(u + [maxk], min_found)
      return
    for i in range(maxk+1):
      jn = tuple( j[m] - ak[m]*i for m in range(len(j)) )
      find_sol(jn, u + [i])

  find_sol(tuple(b), [])
  return min_found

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
