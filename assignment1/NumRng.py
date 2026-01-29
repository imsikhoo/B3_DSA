from time import time_ns
import matplotlib.pyplot as plt


class LCG:
    def __init__(self, seed=1):
        self.a = 1664525
        self.b = 1013904223
        self.c = 1 << 32
        self.state = seed

    def next(self):
        self.state = (self.a * self.state + self.b) % self.c
        return self.state

rng = LCG(seed = time_ns() % (1 << 32))
nums = []
for _ in range(1000):
    nums.append(rng.next() % (10**10))

print(*nums)
plt.figure()
plt.bar(range(1000), nums)
plt.title("Before Sorting")
plt.xlabel("Index")
plt.ylabel("Value")
plt.show()