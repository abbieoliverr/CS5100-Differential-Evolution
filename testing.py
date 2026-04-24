import testbed1 as tb1
import testbed2 as tb2

# Original Plan for testbeds
# List of different Differential Evolution Forms
DE_variations = [
    ("rand", 1, "bin"), ("rand", 1, "exp"),
    ("rand", 2, "bin"), ("rand", 2, "exp"),
    ("best", 1, "bin"), ("best", 1, "exp"),
    ("best", 2, "bin"), ("best", 2, "exp")]

# Testbed 1 Function, Bounds, D - List
testbed_1 = [
    ("Sphere", tb1.f1, -5.12, 5.12, 3),
    ("Rosenbrock's Saddle", tb1.f2, -2.048, 2.048, 2),
    ("Modified Step", tb1.f3, -5.12, 5.12, 5),
    ("Modified Quartic", tb1.f4, -1.28, 1.28, 30),
    ("Shekel's Foxholes", tb1.f5, -65.536, 65.536, 2),
    ("Corana's Parabola", tb1.f6, -1000, 1000, 4),
    ("Griewangk", tb1.f7, -400, 400, 10),
    ("Zimmermann", tb1.f8, 0, 100, 2),
    ("Polynomial Fitting: 60", lambda x: tb1.f9(x, tb1.t8(1.2),
                                                60), -100, 100, 8),
    ("Polynomial Fitting: 100", lambda x: tb1.f9(x, tb1.t16(1.2),
                                                 60), -100, 100, 16)]

# Testbed 2 Function, Bounds, D - List
# UNUSED
testbed_2 = [("Hyper-Ellipsoid - D = 30", tb2.f1, -1, 1, 30),
             ("Hyper-Ellipsoid - D = 100", tb2.f1, -1, 1, 100),
             ("Katsuura - D = 10", tb2.f2, -1000, 1000, 10),
             ("Katsuura - D = 30", tb2.f2, -1000, 1000, 30),
             ("Rastrigin - D = 20", tb2.f3, -600, 600, 20),
             ("Rastrigin - D = 100", tb2.f3, -600, 600, 100),
             ("Griewangk - D = 20", tb2.f4, -600, 600, 20),
             ("Griewangk - D = 100", tb2.f4, -600, 600, 100),
             ("Ackley - D = 30", tb2.f5, -30, 30, 30),
             ("Ackley - D = 100", tb2.f5, -30, 30, 100)]