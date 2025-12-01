import sys

filename = "input.txt"
if len(sys.argv)>1: filename = sys.argv[1]

with open(filename) as file:
  data = [ line.rstrip() for line in file]

#==============================================================================

def part1():
  pos = 50
  nzero = 0
  for d in data:
    dx = int(d[1:])
    s = 1 if d[0]=='R' else -1
    pos = (pos + s*dx)%100
    if pos==0: nzero += 1
  print('part 1:', nzero)

#==============================================================================

def clicks(x, dx):
  nclicks = abs(dx)//100
  if dx > 0: dx -= nclicks*100
  if dx < 0: dx += nclicks*100
  if not 0<x+dx<100 and x!=0: nclicks += 1
  return (x+dx)%100, nclicks

def part2():
  pos = 50
  nzero = 0
  for d in data:
    dx = int(d[1:])
    s = 1 if d[0]=='R' else -1
    pos, dn = clicks(pos, s*dx)
    nzero += dn
  print('part 2:', nzero)

#==============================================================================

part1()
part2()
