import sys
from math import ceil

filename = "input.txt"
if len(sys.argv)>1: filename = sys.argv[1]

with open(filename) as file:
  data = [ line.rstrip() for line in file ]

data = data[0]

data = [ r.split('-') for r in data.split(',') ]

def get_reps(d, maxk=2):
  def get_n1(x, is_max=False, k=2):
    if len(x)<k: return 0 if is_max else 1
    l = len(x)//k
    n1 = int(x[:l])
    nmin = int(str(n1)*k)
    nx = int(x)
    if len(x)%k==0:
      if is_max:
        if nx<nmin: return n1-1
        else:       return n1
      else:
        if nx>nmin: return n1+1
        else:     return n1
    else:
      if is_max: return int('9'*l)
      else:      return int('1' + '0'*l)

  maxk = min(maxk, len(d[1]))
  invalid = set()
  for k in range(2, maxk+1):
    start = get_n1(d[0], False, k)
    end   = get_n1(d[1], True, k)
    for i in range(start, end+1):
      invalid.add(int(str(i)*k))

  return sum(invalid)

#==============================================================================

def part1():
  total = 0
  for d in data:
    total += get_reps(d)
  print('part 1:', total)

#==============================================================================

def part2():
  total = 0
  for d in data:
    total += get_reps(d, 1000)
  print('part 2:', total)

#==============================================================================

part1()
part2()
