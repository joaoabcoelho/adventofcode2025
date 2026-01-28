import sys
from functools import cache

filename = "input.txt"
if len(sys.argv)>1: filename = sys.argv[1]

with open(filename) as file:
  data = [ line.rstrip() for line in file]

tiles = {}
puzzles = []

for d in data:
  if 'x' in d:
    size = [int(d.split('x')[0]) , int(d.split('x')[1].split(':')[0])]
    amounts = [ int(c) for c in d.split(':')[1].split()]
    puzzles.append((size, amounts))
    continue
  if ':' in d:
    k = int(d.split(':')[0])
    continue
  if '#' in d or '.' in d:
    tiles[k] = tiles.get(k,0) + sum( c=='#' for c in d )
    continue

#==============================================================================

def part1():
  valid = 0
  invalid = 0
  for s,a in puzzles:
    if (s[0]//3) * (s[1]//3) >= sum(a):
      valid += 1
    elif sum( v*tiles[k] for k,v in enumerate(a) ) > s[0]*s[1]:
      invalid += 1
    else:
      print(s, a)
      print((s[0]//3) * (s[1]//3), sum(a))
      break
  print('part 1:', valid, invalid)

#==============================================================================

part1()
