import testbed1 as tb1
import algorithms
from prettytable import PrettyTable
# List of different Differential Evolution Forms
DE_variations = [
    ("rand", 1, "bin"), ("rand", 1, "exp"),
    ("rand", 2, "bin"), ("rand", 2, "exp"),
    ("best", 1, "bin"), ("best", 1, "exp"),
    ("best", 2, "bin"), ("best", 2, "exp")]

# Testbed 1
# Label, Function name, Lower Bound, Upper Bound, D, NP, F, CR, T, NV, VTR

testbed_1 = [
    ("Sphere", tb1.f1, -5.12, 5.12, 3, 10, 0.9, 0.1, 0, 1, 0.000001, 0.0001, 1.3),
    ("Rosenbrock's Saddle", tb1.f2, -2.048, 2.048, 10, 10, 0.9, 0.9, 0, 1, 0.000001, 0.0001, 2.9),
    ("Modified Step", tb1.f3, -5.12, 5.12, 10, 10, 0.9, 0, 300, 20, 0.0000001, 0.000001, 2.62),
    ("Modified Quartic", tb1.f4, -1.28, 1.28, 30, 10, 0.9, 0, 300, 30, 15, 0.0001, 2.62),
    ("Shekel's Foxholes", tb1.f5, -65.536, 65.536, 10, 15, 0.9, 0, 3000, 50, 0.998005, 0.0001, 2.62),
    ("Corana's Parabola", tb1.f6, -1000, 1000, 10, 10, 0.5, 0, 100, 100, 0.000001, 0.0001, 2.62), # change back to 50000
    ("Griewangk", tb1.f7, -400, 400, 10, 25, 0.5, 0.2, 10, 50, 0.000001, 0.0001, 1.1),
    ("Zimmermann", tb1.f8, 0, 100, 10, 10, 0.9, 0.9, 5, 5, 0.000001, 0.00001, 2.1)]
    #("Polynomial Fitting: 60", lambda x: tb1.f9(x, tb1.t8(1.2),
    #                                            60), -100, 100, 8, 60, 0.6, 1, 100, 40, 0.000001),
    #("Polynomial Fitting: 100", lambda x: tb1.f9(x, tb1.t16(1.2),
    #                                            60), -100, 100, 16, 100, 0.6, 1, 50000, 150, 0.000001)]

# Creating table for results
table = PrettyTable()
table.field_names = ["Variant", "Function", "NP", "F", "CR", "nfe"]

# Test the DE functions against each other
def test_DE_DE():

    for label, function_name, lower, upper, D, NP, F, CR, T, NV, VTR, TRS, TAS in testbed_1:

        # for each DE variation
        for variant in DE_variations:
            # Empty vector for nfe values
            denfes = []

            # Run algo 30 times to get enough samples for average
            for i in range(30):
                DE_result, DE_score, DE_nfe = algorithms.diffEvolution(function_name, lower, upper, NP, D, F, CR,
                                                                       500, variant[0], variant[1], variant[2], VTR)
                # if the result is better than the target value, add to the list
                if DE_score <= VTR:
                    denfes.append(DE_nfe)
            # if there is something in the list, get the average, if not use "-" as placeholder
            if denfes:
                avg_de = int(sum(denfes) / len(denfes))
            else:
                avg_de = "-"

            # add results to the table
            table.add_row([variant, label, NP, F, CR, avg_de])

    # print the table
    print(table)

test_DE_DE()