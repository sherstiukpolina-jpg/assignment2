# Part 1 question 5

import sys

for line in sys.stdin.readlines()[:-1]:
    num1 = int(line.split()[1])
    num2 = int(line.split()[0].split(":")[1])
    proportion = num2/num1

    print(proportion)

