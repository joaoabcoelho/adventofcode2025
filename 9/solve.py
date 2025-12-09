import sys
import matplotlib.pyplot as plt

filename = "input.txt"
if len(sys.argv)>1: filename = sys.argv[1]

with open(filename) as file:
  data = [ line.rstrip().split(',') for line in file]

data = [ (int(d[0]), int(d[1])) for d in data ]

n = len(data)

def get_area(p1, p2):
  return (abs(p1[0] - p2[0]) + 1) * (abs(p1[1] - p2[1]) + 1)

#==============================================================================

def part1():
  max_area = 0
  for i in range(n):
    for j in range(i+1,n):
      area = get_area(data[i], data[j])
      if area > max_area: max_area = area
  print('part 1:', max_area)

#==============================================================================

lines = {}
vlines = {}
for d in data:
  lines[d[1]] = lines.get(d[1],[]) + [d[0]]
  vlines[d[0]] = vlines.get(d[0],[]) + [d[1]]

for k in lines:
  lines[k] = sorted(lines[k])
for k in vlines:
  vlines[k] = sorted(vlines[k])

def is_inside(p1, p2, verbose=False):

  if p1[0]==p2[0] or p1[1]==p2[1]: return True

  def count_above(p):
    return sum([ 1 for l,r in lines.items()
                 if l<p[1] and r[0]<=p[0]<r[1] ])
                 
  lower_left  = count_above((min(p1[0],p2[0]), max(p1[1],p2[1])))%2==1
  lower_right = count_above((max(p1[0],p2[0]), max(p1[1],p2[1])))%2==1
  upper_left  = count_above((min(p1[0],p2[0]), min(p1[1],p2[1])+1))%2==1
  upper_right = count_above((max(p1[0],p2[0]), min(p1[1],p2[1])+1))%2==1

  if verbose:
    llx = min(p1[0],p2[0])
    lly = max(p1[1],p2[1])
    print(llx, lly, count_above((llx, lly)))
    for l,r in lines.items():
      if l<lly and r[0]<=llx<r[1]:
        print(l, r)

  return lower_left and lower_right and upper_left and upper_right

def lines_cross(p1, p2):
  edges = [ (p1, (p1[0], p2[1])),
            (p1, (p2[0], p1[1])),
            (p2, (p1[0], p2[1])),
            (p2, (p2[0], p1[1])) ]
  def cross(l1, l2):
    if l1[0][0]==l1[1][0] and l2[0][0]==l2[1][0]: return False
    if l1[0][1]==l1[1][1] and l2[0][1]==l2[1][1]: return False
    if l1[0][0]==l1[1][0]:
      return min(l1[0][1], l1[1][1]) < l2[0][1] < max(l1[0][1], l1[1][1]) and \
             min(l2[0][0], l2[1][0]) < l1[0][0] < max(l2[0][0], l2[1][0])
    return min(l1[0][0], l1[1][0]) < l2[0][0] < max(l1[0][0], l1[1][0]) and \
           min(l2[0][1], l2[1][1]) < l1[0][1] < max(l2[0][1], l2[1][1])

  for l,r in lines.items():
    for e in edges:
      if cross(((r[0],l),(r[1],l)), e):
        return True
  for l,r in vlines.items():
    for e in edges:
      if cross(((l, r[0]),(l, r[1])), e):
        return True
  return False

all_squares = sorted([ (get_area(data[i], data[j]), data[i], data[j])
                       for i in range(n) for j in range(i+1, n) ])[::-1]


def part2():
  max_area, b1, b2 = all_squares[0]
  for area, p1, p2 in all_squares:
    if not is_inside(p1, p2): continue
    if lines_cross(p1, p2): continue
    max_area = area
    b1 = p1
    b2 = p2
    break
  print('part 2:', max_area)

#==============================================================================

part1()
part2()
