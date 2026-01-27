import sys
from functools import cache

filename = "input.txt"
if len(sys.argv)>1: filename = sys.argv[1]

with open(filename) as file:
  data = [ line.rstrip() for line in file]

connections = {}
for d in data:
  k = d.split(':')[0]
  v = d.split(':')[1].split()
  connections[k] = v

backwards = {}
for k,v in connections.items():
  for p in v:
    backwards[p] = backwards.get(p, []) + [k]

@cache
def paths(a, b):
  if a==b: return 1
  return sum(paths(a, c) for c in backwards.get(b, []))

#==============================================================================

def part1():
  print('part 1:', paths('you', 'out'))

#==============================================================================

def part2():
  print('part 2:', paths('svr', 'fft') * 
                   paths('fft','dac') * 
                   paths('dac','out'))

#==============================================================================

part1()
part2()
