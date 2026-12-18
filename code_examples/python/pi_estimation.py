import random

N = 10000
success = 0

for i in range(10000):
    x = random.random()
    y = random.random()

    if (x ** 2 + y ** 2) < 1:
        success += 1

print(success / N * 4)
    

