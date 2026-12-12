import sys

sys.stdin = open("day1/day1.in", "r")
sys.stdout = open("day1/day1.out", "w")

from collections import Counter
from math import prod
freq = Counter(sys.stdin.read().split())
print(prod(int(item[0]) for item in freq.most_common(3)))

print(prod(int(item[0]) for item in freq.most_common()[:-3-1:-1]))