from collections import Counter
from math import prod
from pathlib import Path

data_test = Path(__file__).parent.parent.joinpath("test.txt").read_text().splitlines()
data = Path(__file__).parent.parent.joinpath("input.txt").read_text().splitlines()

counts = [i for i, _ in Counter(data).most_common()]
p1 = int(counts[0]) * int(counts[1]) * int(counts[2])
p2 = int(counts[-1]) * int(counts[-2]) * int(counts[-3])

p1a = prod(map(int, counts[:3]))
p2a = prod(map(int, counts[-3:]))

print(p1, p1a)
print(p2, p2a)
