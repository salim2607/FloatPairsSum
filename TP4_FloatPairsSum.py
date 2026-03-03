import random
from math import sqrt, exp, pow, sin

# importation de problem
from jmetal.core.problem import Problem
from jmetal.core.solution import FloatSolution
from random import randint

# declaration des algos
from jmetal.algorithm.multiobjective.nsgaii import NSGAII
from jmetal.algorithm.multiobjective.ibea import IBEA
from jmetal.algorithm.multiobjective.spea2 import SPEA2
from jmetal.algorithm.multiobjective.moead import MOEAD
from jmetal.algorithm.multiobjective.hype import HYPE

from jmetal.operator.crossover import SBXCrossover
from jmetal.operator.mutation import PolynomialMutation
from jmetal.util.termination_criterion import StoppingByEvaluations
from jmetal.lab.visualization.plotting import Plot
from jmetal.util.solution import *
from jmetal.core.quality_indicator import *

from jmetal.util.aggregation_function import *

# definition du nouveau probleme MO FloatPairsSum
class FloatPairsSum(Problem):

    def __init__(self, number_of_floats, min_value, max_value):
        super().__init__()

        self.number_of_floats = number_of_floats
        self.min_value = min_value
        self.max_value = max_value
        self.lower_bound = [self.min_value] * number_of_floats
        self.upper_bound = [self.max_value] * number_of_floats

        self.number_of_objectives = 2
        self.obj_directions = [self.MINIMIZE, self.MINIMIZE]
        self.obj_labels = ['FloatPairs','FloatSum']

    def number_of_variables(self) -> int:
        return self.number_of_floats

    def number_of_objectives(self) -> int:
        return 2

    def number_of_constraints(self) -> int:
        return 0

    def evaluate(self, solution) :
        #creation de la chaine
        str1 = ""
        for i in range(len(solution.variables)):
            if solution.variables[i] > 0 :
                str1 +='1'
            else :
                str1 += '0'
        #print(str1)
        nb1=str1.count("01", 0,len(str1))
        nb2=str1.count("10", 0,len(str1))
        solution.objectives[0] = -nb1-nb2
        solution.objectives[1] = -sum(solution.variables)

        return solution

    def create_solution(self):
        new_solution = FloatSolution(
            self.lower_bound, self.upper_bound, self.number_of_objectives, self.number_of_constraints()
        )
        new_solution.variables = [
            random.uniform(self.lower_bound[i] * 1.0, self.upper_bound[i] * 1.0)
            for i in range(self.number_of_variables())
        ]
        return new_solution

    def name(self):
        return 'FloatPairs'

problem = FloatPairsSum(50,-10,10)

max_evaluations = 1000

# On definit l'algo NSGA II
algorithm = NSGAII(
    problem=problem,
    population_size=100,
    offspring_population_size=100,
    mutation=PolynomialMutation(0.1),
    crossover=SBXCrossover(0.9),
    termination_criterion=StoppingByEvaluations(max_evaluations)
)

# On le fait tourner
print("Run NSGA")
algorithm.run()
solutions = algorithm.result()


# On stocke le front pareto
front = get_non_dominated_solutions(solutions)


# Save results to file
print_function_values_to_file(front, "FUN." + algorithm.label)
print_variables_to_file(front, "VAR." + algorithm.label)

print(f"Algorithm: {algorithm.get_name()}")
print(f"Problem: {problem.name()}")
print(f"Computing time: {algorithm.total_computing_time}")

# Calcul de métriques
# HyperVolume(reference_point=[0, 0]).compute(front)
indicator = HyperVolume([0, 0])
objectives = []
for solution in solutions:
    print(f"Solution (o1:{solution.objectives[0]} o2:{solution.objectives[1]}) {solution.variables}")
    objectives.append(solution.objectives)
    hv = round(indicator.compute(objectives), 0)
print(f"Hypervolume: ", str(hv))
