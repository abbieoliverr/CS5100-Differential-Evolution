import random

import numpy as np
import math
# De Jong Test Functions

# 1. Sphere
# bounds [-5.12, 5.12]
# D = 3
def f1(x):
    sum = 0
    for xi in x:
        sum += xi**2
    return sum

# 2. Rosenbrock's Saddle
# bounds [-2.048, 2.048]
# D: 2
def f2(x):
    return 100 * (x[0]**2 - x[1])**2 + (1 - x[0])**2

# 3. Modified Step
# bounds [-5.12, 5.12]
# D: 5
def f3(x):
    returnCost = 0
    for xi in x:
        if -5.12 <= xi <= 5.12:
            returnCost += 30 + math.floor(xi)
        else:
            if xi < -5.12:
                returnCost += 30 + math.copysign(1, -xi - 5.12)
            else:
                returnCost += 30 + math.copysign(1, xi - 5.12)

    return returnCost

# 4. Modified Quartic
# bounds [-1.28, 1.28]
# D: 30
def f4(x):
    returnCost = 0
    D = len(x)
    for j in range(D):
        eta = random.random()
        returnCost += (j * x[j]**4 + eta)
    return returnCost


# 5. Shekel's Foxholes
# bounds [-65.536, 65.536]
# D = 2
def f5(x):
    returnCost = 0
    a1 = [-32, -16, 0, 16, 32,
          -32, -16, 0, 16, 32,
          -32, -16, 0, 16, 32,
          -32, -16, 0, 16, 32,
          -32, -16, 0, 16, 32]
    a2 = [-32, -32,-32,-32,-32,
          -16,-16,-16,-16,-16,
          0,0,0,0,0,
          16,16,16,16,16,
          32,32,32,32,32, ]

    isum = 0
    nonzero = 1e-15
    for i in range(25):

        jsum = (x[0] - a1[i])**6 + (x[1] - a2[i])**6
        isum += 1 / (jsum + nonzero)

    return 1 / (.002 + isum)


# 6. Corana's Parabpla
# bounds [-1000, 1000]
# D : 4
def f6(x):
    returnCost = 0
    dj = [1, 1000, 10, 100]
    def z(xi):
        return math.floor(abs(xi / 0.2) + 0.49999) * math.copysign(1, xi) * 0.2
    for i in range(len(x)):
        if abs(x[i] - z(x[i])) < 0.05:
            returnCost += 0.15 * (z(x[i]) - 0.05 * math.copysign(1, z(x[i])))**2 * dj[i]
        else:
            returnCost += dj[i] * x[i]**2

    return returnCost


# 7. Griewangk
# bounds [-400, 400]
# D: 10
def f7(x):
    returnCost = 0
    product = 1
    for i in range(len(x)):
        product *= math.cos(x[i - 1] / math.sqrt(i + 1))

    sum = 0
    for i in range(len(x)):
        sum += x[i]**2 / 4000

    return sum - product + 1

# 8. Zimmermann
# bounds [0, 100]
# D: 2
def f8(x):
    def h1(x): return 9 - x[0] - x[1]
    def h2(x): return (x[0] - 3)**2 + (x[1] - 2)**2 - 16
    def h3(x): return x[0] * x[1] - 14
    def p(xi) : return 100 * (1 + xi)

    maximum = max(h1(x), p(h2(x)) * math.copysign(1, h2(x)),
                  p(h3(x)) * math.copysign(1, h3(x)),
                  p(-x[0]) * math.copysign(1, -x[0]),
                  p(-x[1]) * math.copysign(1, -x[1]))

    return maximum


# 9. Polynomial Fitting
# bounds [-100, 100], N=60, alpha=t8(1.2)
# bounds [-1000, 1000], N=100, alpha=t16(1.2)
# D: 2k
def t8(z): return 1 - 32*(z**2) + 160*(z**4) - 256*(z**6) + 128*(z**8)
def t16(z): return 1 - 128*(z**2) + 2688*(z**4) - 21504*(z**6) + 84480*(z**8) - 180224*(z**10) + 212992*(z**12) - 131072*(z**14) + 32768*(z**16)

def f9(x, alpha, N):
    def h4(x, z):
        return sum(xi * (z ** j) for j, xi in enumerate(x))
    first = 0
    for n in range(1, N + 1):
        first += math.copysign(1, (-1 + h4(x, N/n))) * (-1 + h4(x, N/n))**2

    second = 0
    for n in range(1, N + 1):
        second += math.copysign(1, (-1 - h4(x, N/n))) * (-1 - h4(x, N/n))**2

    third = math.copysign(1, alpha - h4(x, 1.2)) * (alpha - h4(x, 1.2))**2

    fourth = math.copysign(1, alpha - h4(x, -1.2)) * (alpha - h4(x, -1.2))**2

    return first + second + third + fourth








