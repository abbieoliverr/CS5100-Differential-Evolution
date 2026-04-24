from datetime import time
from prettytable import PrettyTable
import testbed1 as tb1
import algorithms

# The form of DE I am using
de_form = ["rand", 1, "bin"]

# The algorithms
algos = ["ANM", "ASA", "DE"]


# Creating table labels for the later table
table = PrettyTable()
table.field_names = ["Function", "ANM - T", "ANM - NV", "ANM - nfe", "ASA - TRS",
                  "ASA - TAS", "ASA - nfe", " DE NP", "DE F", "DE CR", "DE nfe"]

# Testbed 1
# Label, Function name, Lower Bound, Upper Bound, D, NP, F, CR, T, NV, VTR, TRS, TAS
testbed_1 = [
    ("Sphere", tb1.f1, -5.12, 5.12, 3, 5, 0.9, 0.1, 0, 1, 0.000001, 0.0001, 1.3),
    ("Rosenbrock's Saddle", tb1.f2, -2.048, 2.048, 2, 10, 0.9, 0.9, 0, 1, 0.000001, 0.0001, 2.9),
    ("Modified Step", tb1.f3, -5.12, 5.12, 5, 10, 0.9, 0, 300, 20, 0.0000001, 0.000001, 2.62),
    ("Modified Quartic", tb1.f4, -1.28, 1.28, 30, 10, 0.9, 0, 300, 30, 15, 0.0001, 2.62),
    ("Shekel's Foxholes", tb1.f5, -65.536, 65.536, 2, 15, 0.9, 0, 3000, 50, 0.998005, 0.0001, 2.62),
    ("Corana's Parabola", tb1.f6, -1000, 1000, 4, 10, 0.5, 0, 100, 100, 0.000001, 0.0001, 2.62), # change back to 50000
    ("Griewangk", tb1.f7, -400, 400, 10, 25, 0.5, 0.2, 10, 50, 0.000001, 0.0001, 1.1),
    ("Zimmermann", tb1.f8, 0, 100, 2, 10, 0.9, 0.9, 5, 5, 0.000001, 0.00001, 2.1)]
    #("Polynomial Fitting: 60", lambda x: tb1.f9(x, tb1.t8(1.2),
    #                                           60), -100, 100, 8, 60, 0.6, 1, 100, 40, 0.000001),
    #("Polynomial Fitting: 100", lambda x: tb1.f9(x, tb1.t16(1.2),
    #                                             60), -100, 100, 16, 100, 0.6, 1, 50000, 150, 0.000001)]

# Testing DE against the 2 annealing functions
def test_DE_Annealing():
    for index, data in enumerate(testbed_1):
        label, function_name, lower, upper, D, NP, F, CR, T, NV, VTR, TRS, TAS = data
        bounds_for_annealing = [(lower, upper)] * D

        # to store the nfe values for each iteration
        DE_nfes = []
        ANM_nfes = []
        ASA_nfes = []
        for i in range(30):
            # run the test
            DE_result, DE_score, DE_nfe = algorithms.diffEvolution(function_name, lower, upper, NP, D, F, CR, 1000, "rand", 1, "bin", VTR)
            ANM_result, ANM_score, ANM_nfe = algorithms.annealedNelderMead(function_name, bounds_for_annealing, NV, T, D, VTR)
            ASA_result, ASA_score, ASA_nfe = algorithms.adaptiveSimulatedAnnealing(function_name, bounds_for_annealing, 1000, T, VTR, TRS, TAS)

            # if the score is less than the target value, add it to the list
            if DE_score <= VTR:
                DE_nfes.append(DE_nfe)
            if ANM_score <= VTR:
                ANM_nfes.append(ANM_nfe)
            if ASA_score <= VTR:
                ASA_nfes.append(ASA_nfe)

        # if it never gets to a score lower than the target value, use "-" as a placeholder
        if DE_nfes:
            DE_avg = int(sum(DE_nfes) / len(DE_nfes))
        else:
            DE_avg = "-"

        if ANM_nfes:
            ANM_avg = int(sum(ANM_nfes) / len(ANM_nfes))
        else:
            ANM_avg = "-"

        if ASA_nfes:
            ASA_avg = int(sum(ASA_nfes) / len(ASA_nfes))
        else:
            ASA_avg = "-"

        # add the results to the table
        table.add_row([label, T, NV, ANM_avg, TRS, TAS, ASA_avg, NP, F, CR, DE_avg])
    # print the table
    print(table)

test_DE_Annealing()