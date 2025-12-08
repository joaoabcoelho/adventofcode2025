import sys

filename = "input.txt"
if len(sys.argv)>1: filename = sys.argv[1]

with open(filename) as file:
  data = [ line.rstrip() for line in file]

fresh_ranges = []
ingredients = []
for d in data:
  if not d: continue
  if '-' in d:
    r = d.split('-')
    fresh_ranges.append([int(r[0]), int(r[1])])
  else: ingredients.append(int(d))

def is_fresh(x):
  for r in fresh_ranges:
    if x in range(r[0], r[1]+1): return 1
  return 0

#==============================================================================

def part1():
  total = sum( is_fresh(i) for i in ingredients )    
  print('part 1:', total)

#==============================================================================

fresh_ranges = sorted(fresh_ranges, key=lambda x: x[0])
merged_ranges = [fresh_ranges[0]]
for i in range(1, len(fresh_ranges)):
  if fresh_ranges[i][0]>merged_ranges[-1][1]:
    merged_ranges.append(fresh_ranges[i])
  else:
    r0 = min(merged_ranges[-1][0], fresh_ranges[i][0])
    r1 = max(merged_ranges[-1][1], fresh_ranges[i][1])
    merged_ranges[-1] = [r0, r1]

def part2():
  total = 0
  for r in merged_ranges: total += int(r[1]) - int(r[0]) + 1
  print('part 2:', total)

#==============================================================================

part1()
part2()
