import sys

filename = "input.txt"
if len(sys.argv)>1: filename = sys.argv[1]

with open(filename) as file:
  data = [ list(line.rstrip()) for line in file]

def is_accessible(x, px, py):
  if x[py][px]!='@': return 0
  nx = len(x[0])
  ny = len(x)
  nrolls = 0
  for dx in range(-1,2):
    for dy in range(-1,2):
      if dx==0 and dy==0: continue
      if not 0<=px+dx<nx or not 0<=py+dy<ny: continue
      if x[py+dy][px+dx]=='@': nrolls += 1
  if nrolls<4: return 1
  return 0

#==============================================================================

def part1():
  total = sum( is_accessible(data, px, py)
               for px in range(len(data[0])) 
               for py in range(len(data)))
  print('part 1:', total)

#==============================================================================

def part2():
  is_finished = False
  total = 0
  while not is_finished:
    is_finished = True
    for px in range(len(data[0])):
      for py in range(len(data)):
        if is_accessible(data, px,py):
          data[py][px] = 'x'
          is_finished = False
          total += 1
  print('part 2:', total)

#==============================================================================

part1()
part2()
