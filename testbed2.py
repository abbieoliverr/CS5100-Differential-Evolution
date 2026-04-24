# testbed for  evolutionary algorithms

#UNUSED
import math


# 1. Hyper-Ellipsoid
# bounds [-1, 1]
# D: D
def f1(x):
    returnCost = 0
    for j in range(len(x)):
        returnCost += (j + 1) ** 2 * x[j] ** 2

    return returnCost

# 2. Katsuura
# bounds [-1000, 1000]
def f2(x):
    beta = 32
    returnCost = 1
    for j in range(len(x)):
        sum = 0
        for k in range(beta + 1):
            sum += abs(2**k * x[j] - round(2**k * x[j]))
        returnCost *= 1 + (j + 1) * sum

    return returnCost

# 3. Rastrigin
# bounds [-600, 600]
def f3(x):
    D = len(x)
    returnCost = 0
    for j in range(D):
        returnCost += (x[j]**2 - 10 * math.cos(2*math.pi * x[j]))

    return D * 10 + returnCost

# 4. Griewangk
# bounds [-600, 600]
def f4(x):
    product = 1
    for i in range(len(x)):
        product *= math.cos(x[i] / math.sqrt(i + 1))

    sum = 0
    for i in range(len(x)):
        sum += x[i]**2 / 4000

    return sum - product + 1

# 5. Ackley
# bounds [-30, 30]

def f5(x):
    D = len(x)

    first = 0
    for j in range(D):
        first += x[j]**2

    second = 0
    for j in range(D):
        second += math.cos(2 * math.pi * x[j])

    return -20 * math.exp(-0.02 * math.sqrt(D**(-1) * first)) - math.exp(D**(-1) * second) + 20 + math.exp(1)


