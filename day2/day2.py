import sys
from collections import Counter
sys.stdin = open("day2/day2.in", "r")
sys.stdout = open("day2/day2.out", "w")

colors = "roygbv"
total = 0
program = sys.stdin.read().strip()
count = Counter(program)

for ch in program:
    total += 1

    while colors[total % 6] != ch:
        total += 1

print(total)

total = 0
for i in range(len(program)):
    for distance in range(6,0,-1):
        curr = colors[(total+distance) % 6]
        if count[curr] > 0:
            total += distance
            count[curr] -= 1
            break
print(total)