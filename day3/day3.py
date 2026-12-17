import sys

sys.stdin = open("day3/day3.in", "r")
sys.stdout = open("day3/day3.out", "w")
grid = [line.strip() for line in sys.stdin if line.strip()]

rows = len(grid)
cols = len(grid[0]) if rows > 0 else 0


count = 0

for r in range(rows - 1):
  for c in range(cols - 1):
    if grid[r][c] != '#':
      continue

    max_s = min(rows - 1 - r, cols - 1 - c)
    for s in range(1, max_s + 1):
        if (grid[r][c + s] == '#' and grid[r + s][c] == '#' and grid[r + s][c + s] == '#'):
            count += 1
print(count)


### part 2
trees = {
    (r, c)
    for r in range(rows)
    for c in range(cols)
    if grid[r][c] == '#'
}


count = 0

for r1, c1 in trees:
    for r2, c2 in trees:
        if (r1, c1) == (r2, c2):
            continue

        dr = r2 - r1
        dc = c2 - c1

        C = (r1 - dc, c1 + dr)
        D = (r2 - dc, c2 + dr)

        if C in trees and D in trees:
            count += 1

print(count // 4)