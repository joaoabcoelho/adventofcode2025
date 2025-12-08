import sys

filename = "input.txt"
if len(sys.argv)>1: filename = sys.argv[1]

with open(filename) as file:
  data = [ list(line.rstrip()) for line in file]

nx = len(data[0])
ny = len(data)

def get_start():
  for x in range(nx):
    for y in range(ny):
      if data[y][x] == 'S': return (x,y)

def propagate(beam):
  if beam[1]==ny-1: return set()
  down = (beam[0], beam[1] + 1)
  if data[down[1]][down[0]]=='.': return {down}
  return { (down[0]-1, down[1]), (down[0]+1, down[1]) }

#==============================================================================

def part1():
  beams = { get_start() }
  total = 0
  while beams:
    new_beams = set()
    for b in beams:
      step = propagate(b)
      if len(step)>1: total += 1
      new_beams = new_beams.union(step)
    beams = new_beams
  print('part 1:', total)

#==============================================================================

def part2():
  beams = { get_start(): 1 }
  total = 0
  while beams:
    new_beams = {}
    for b in beams:
      for s in propagate(b):
        new_beams[s] = new_beams.get(s,0) + beams[b]
    if new_beams: total = sum( v for v in new_beams.values() )
    beams = new_beams
  print('part 2:', total)

#==============================================================================

part1()
part2()
