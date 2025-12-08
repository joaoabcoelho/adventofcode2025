import sys

filename = "input.txt"
if len(sys.argv)>1: filename = sys.argv[1]

with open(filename) as file:
  data = [ line.rstrip() for line in file]

def get_largest(row, n):
  j = row[:n]
  for i in range(n,len(row)):
    maxt = j
    for k in range(n):
      t = j[:k] + j[k+1:] + row[i]
      if int(t)>int(maxt):
        maxt = t
    j = maxt
  return int(j)

#==============================================================================

def part1():
  total = sum( get_largest(d, 2) for d in data )
  print('part 1:', total)

#==============================================================================

def part2():
  total = sum( get_largest(d, 12) for d in data )
  print('part 2:', total)

#==============================================================================

part1()
part2()
