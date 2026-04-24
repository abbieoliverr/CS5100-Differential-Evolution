import testbed2 as tb2
import algorithms

# Testbed 2 Function, Bounds, D - List
testbed_2 = [("Hyper-Ellipsoid - D = 30", tb2.f1, -1, 1, 30, 100),
             ("Hyper-Ellipsoid - D = 100", tb2.f1, -1, 1, 100, 100),
             ("Katsuura - D = 10", tb2.f2, -1000, 1000, 10, 100),
             ("Katsuura - D = 30", tb2.f2, -1000, 1000, 30, 100),
             ("Rastrigin - D = 20", tb2.f3, -600, 600, 20, 100),
             ("Rastrigin - D = 100", tb2.f3, -600, 600, 100, 100),
             ("Griewangk - D = 20", tb2.f4, -600, 600, 20, 100),
             ("Griewangk - D = 100", tb2.f4, -600, 600, 100,100),
             ("Ackley - D = 30", tb2.f5, -30, 30, 30, 100),
             ("Ackley - D = 100", tb2.f5, -30, 30, 100,100)]


def test_DE_Annealing():
    for label, function_name, lower, upper, D, NP in testbed_2:

        #FOR TESTING BECAUSE LARGE WILL TAKE LONG TIME
        NV = 150
        DE_result, DE_score, DE_nfe = algorithms.diffEvolution(function_name, NP, D, 0.9, 0, NV, "rand", 1, "bin")
        ANM_result, ANM_score, ANM_nfe = algorithms.breederGeneticAlgorithm(function_name, lower, upper, D)
        ASA_result, ASA_score, ASA_nfe = algorithms.easy(function_name, lower, upper, D, D, NP)

        print(label)
        print("DE Result: ", DE_result, "DE Score: ", DE_score, "DE nfe: ", DE_nfe)
        print("ANM Result: ", ANM_result, "ANM Score: ", ANM_score, "ANM nfe: ", ANM_nfe)
        print("ASA Result: ", ASA_result, "ASA Score: ", ASA_score, "ASA nfe: ", ASA_nfe)

test_DE_Annealing()