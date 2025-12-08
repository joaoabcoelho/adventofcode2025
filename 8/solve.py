import sys

filename = "input.txt"
if len(sys.argv)>1: filename = sys.argv[1]

with open(filename) as file:
  data = [ line.rstrip().split(',') for line in file]

n = len(data)
pairs = []
for i in range(n):
  for j in range(i+1, n):
    dist = sum( (int(data[i][k]) - int(data[j][k]))**2 for k in range(3))
    pairs.append((dist, i, j))

pairs = sorted(pairs)

#==============================================================================

def part1():
  circuits = { i: {i} for i in range(n) }
  npairs = 10
  if filename == 'input.txt': npairs = 1000
  for p in pairs[:npairs]:
    new_circuit = circuits[p[1]].union(circuits[p[2]])
    for c in new_circuit:
      circuits[c] = new_circuit
  circuits = { frozenset(c) for c in circuits.values() }
  top3 = sorted([ len(c) for c in circuits ])[-3:]
  total = 1
  for t in top3: total *= t
  print('part 1:', total)

#==============================================================================

def part2():
  total = 0
  circuits = { i: {i} for i in range(n) }
  for p in pairs:
    new_circuit = circuits[p[1]].union(circuits[p[2]])
    for c in new_circuit:
      circuits[c] = new_circuit
    if len(new_circuit)==n:
      total = int(data[p[1]][0]) * int(data[p[2]][0])
      break
  print('part 2:', total)

#==============================================================================

part1()
part2()
