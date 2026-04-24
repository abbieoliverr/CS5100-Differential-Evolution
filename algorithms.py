import random

from scipy.optimize import dual_annealing, basinhopping
import numpy as np
import pygad

import math

import cma
import deap
from scipy.stats import alpha


# x = vector to be mutated ( "rand" or "best" )
# y = number of difference vectors used
# z = crossover scheme ("bin")
# NP = the population size
# F = the scaling factor
# CR = the crossover constant
# D = the number of dimensions of the parameter vectors
# VTR = value to reach


# Uses NP D-dimensional vectors as a population for each generation
def diffEvolution(costFunction, lower, upper, NP, D, F, CR, gen_max, x, y, z, VTR):
    nfe = 0    # number of function evaluations
    # Initial vector population chosen randomly, covers entire parameter space
    x1 = np.random.uniform(lower, upper, size=(NP, D))
    # Initializing a second vector population the same size as the initial
    # Filled with zeros temporarily as placeholders
    x2 = np.zeros_like(x1)

    # Applying the cost function to every individual in the population
    cost = np.full(NP, np.inf)
    for i in range(NP):
        cost[i] = costFunction(x1[i])
        # cost function evaluated
        nfe += 1
        # if the value to reach is reached
        if np.min(cost) <= VTR:
            return x1[np.argmin(cost)], cost[np.argmin(cost)], nfe


    # Loop through generations
    for count in range(gen_max): # stop when reach max generation

        # loop through population
        for i in range(NP):
            # Keep list of all possible positions of vectors in the population
            # to select two (or 4 if y=2) population vectors to be used in mutation
            indices = list(range(NP))
            # remove the current vector from the options
            indices.remove(i)

            # MUTATION

            # If the given parameter is "rand"
            # This uses a randomly chosen population vector
            # as the vector to be mutated
            if (x == "rand"):
                # taking 3 random indices
                a, b, c = random.sample(indices, 3)
                # removing the third index (a and b are removed later)
                indices.remove(c)

            # If the given x is "best"
            # Uses vector of lowest cost from the current population
            # as the vector to be mutated
            if (x == "best"):
                # Get the index of the vector of lowest cost
                c = np.argmin(cost)
                # If c is not the index of this current vector
                # remove c from indices
                if c in indices:
                    indices.remove(c)
                # Take two random indices from the remaining indices
                a, b = random.sample(indices, 2)

            # Remove index a and b
            indices.remove(a)
            indices.remove(b)

            # after selecting the indices
            # Perform mutation:
            # generate a mutant vector
            # take the vectors in x1 at the position of the variables found earlier
            # scale the difference between vectors in positions a and b
            # by the given scaling factor F
            # Add that difference to the vector in position c
            # (Random vector + weighted differentials)
            replace = x1[c] + F * (x1[a] - x1[b])

            # If 2 difference vectors are to be used:
            if (y == 2):
                # Get another two random indices
                d, e = random.sample(indices, 2)
                # use this function instead to use two difference vectors
                replace = x1[c] + F * (x1[a] + x1[d] - x1[b] - x1[e])



            # CROSSOVER:
            # To increase diversity of parameter vectors
            # Create trial vector
            trial = np.zeros(D)

            # If z is "bin"
            # Crossover due to independent binomial experiments
            # Each value in the target vector has a chance to be replaced
            # by the corresponding value of the mutated vector
            if (z == "bin"):
                # for index 1 to D
                for j in range(0, D):
                    # Generate a vector of values randomly sampled from
                    # A uniform distribution of 0 to 1
                    randb = np.random.uniform(0, 1, size=D)
                    # Take the jth evaluation
                    randbj = randb[j]
                    # If it is less than the crossover constant,
                    # Replace the trial vector's jth value with
                    # the jth value in the mutated vector
                    if (randbj < CR) or (j == random.randrange(0, D)):
                        trial[j] = replace[j]
                    else:
                        # otherwise, replace the jth value in the trial vector
                        # with the jth value from the original vector
                        trial[j] = x1[i][j]



            # If z is "exp"
            # Crossover due to exponential
            # 2 indices are randomly chosen so that the values between
            # those indices in the mutated vector replace
            # the values between those indices in the target vector
            elif (z == "exp"):
                # random starting point
                j = random.randrange(0, D)

                # Number of values between the two points
                # Starts at 1, increases if random sample is less than the
                # crossover constant
                length = 1
                # While the sample is less than the CR and
                # Not at the end of the vector yet
                while (np.random.uniform(0, 1) < CR) and (length < D):
                    # increase length
                    length += 1

                # Crossover on the subset of elements of length length in the trial vector
                # starting at index j
                for k in range(length):
                    cross = (j + k) % D
                    trial[cross] = replace[cross]

            # Evaluation and selection
            # Apply the cost function to every element in the trial vector
            score = costFunction(trial)
            # Increase the number of function evaluations
            nfe += 1
            # If the trial improves on the original cost
            if (score <= cost[i]):
                # take the trial values as the values for
                # the current individual in the secondary array (x2)
                for j in range(0, D):
                    x2[i][j] = trial[j]
                cost[i] = score # store the improved cost
            else: # otherwise, take the original individual values
                # as the individual values for the secondary array
                for j in range(0, D):
                    x2[i][j] = x1[i][j]

            # If value to reach is reached
            if score <= VTR:
                return x2[i], score, nfe

        # End of population loop
        # secondary array becomes primary for next generation
        for i in range(0, NP):
            for j in range(0, D):
                x1[i][j] = x2[i][j]


    # get the index of the lowest cost
    lowest = np.argmin(cost)
    # Return the vector that had the lowest cost, the actual lowest cost,
    # and the number of function evaluations completed
    return x1[lowest], cost[lowest], nfe

# Annealing Algorithms
# Using pre-existing Python functions

# ANM generates random parameter deviations
def annealedNelderMead(costFunction, bounds, gen_max, temp, D, VTR):
    #x0 is the initial guess so using a vector of average between bounds
    x0 = []
    for b in bounds:
        lower = b[0]
        upper = b[1]
        x0.append(((lower + upper) / 2))
    x0 = np.array(x0)
    # Stop function when VTR is reached
    def callback(x, f, accept):
        if f <= VTR:
            return True
        else:
            return False

    # Scipy's basinhopping function
    # finds the global minimum of a function using the basin-hopping algo
    # local search algorithm is nelder mead
    nelderMead = basinhopping(costFunction, x0,
                              niter=gen_max, T=temp,
                              callback=callback,
                              minimizer_kwargs={"method": "nelder-mead", "bounds": bounds})
    # x is the optimal input vector
    # fun is the value of the cost function with the optimal input vector
    # nfev is the total number of function evaluations
    return nelderMead.x, nelderMead.fun, nelderMead.nfev



def adaptiveSimulatedAnnealing(costFunction, bounds, gen_max, temp, VTR, TRS, TAS):
    # Scipy's dual_annealing function
    # Finds the global minimum using dual_annealing

    # temp cant be 0
    if temp == 0:
        temp = 1.0

    # Stop function when VTR is reached
    def callback(x, f, accept):
        if f <= VTR:
            return True
        else:
            return False

    adaptive = dual_annealing(costFunction, bounds,
                              maxiter=gen_max, initial_temp=temp,
                              callback=callback,
                              visit=TAS,
                              restart_temp_ratio=TRS)

    # x is the optimal input vector
    # fun is the value of the cost function with the optimal input vector
    # nfev is the total number of function evaluations
    return adaptive.x, adaptive.fun, adaptive.nfev

