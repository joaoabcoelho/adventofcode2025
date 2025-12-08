import sys

filename = "input.txt"
if len(sys.argv)>1: filename = sys.argv[1]

with open(filename) as file:
  data = [ line.rstrip() for line in file]

puzzles = [0]
for i in range(len(data[0])):
  is_break = True
  for r in range(len(data)):
    if data[r][i] != ' ':
      is_break = False
      break
  if is_break: puzzles.append(i+1)

#==============================================================================

def part1():
  total = 0
  for p in puzzles:
    op = data[-1][p:].split()[0]
    v = int(data[0][p:].split()[0])
    for e in range(1,len(data)-1):
      if op=='+': v += int(data[e][p:].split()[0])
      else:       v *= int(data[e][p:].split()[0])
    total += v
  print('part 1:', total)

#==============================================================================

def part2():
  total = 0
  for p in puzzles:
    op = data[-1][p:].split()[0]
    end = len(data[0])
    for pn in puzzles:
      if pn>p:
        end = pn-1
        break
    def get_value(col):
      s = ''
      for row in range(0, len(data)-1):
        if col>=len(data[row]): continue
        s += data[row][col]
      return int(s)
    v = get_value(p)
    for e in range(p+1,end):
      if op=='+': v += get_value(e)
      else:       v *= get_value(e)
    total += v
  print('part 2:', total)

#==============================================================================

part1()
part2()
