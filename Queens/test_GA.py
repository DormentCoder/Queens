import pytest
import config
from GA import GA
from world import World
from utils import Pose
  
def test_selection():
    world = World()
    ga = GA(world)
    ga.population = [[4, 5, 0, 0, 7, 7, 1, 6], [3, 6, 0, 2, 4, 1, 7, 5], [5, 2, 0, 7, 3, 1, 6, 4]]    
    ga.calculate_fitness_of_population()
    winner = ga.perform_tournament_selection() 
    print( winner )
    assert winner == [5, 2, 0, 7, 3, 1, 6, 4]

def test_crossover(): 
    crossover_point = 2
    print("To run the crossover test, set your crossover point to", crossover_point, " (instead of using a random point).")
    config.CROSSOVER_RATE = 1    
    world = World()
    ga = GA(world)
    parent1 = [0 for _ in range(config.NUMBER_OF_QUEENS)]
    parent2 = [world.maxy for _ in range(config.NUMBER_OF_QUEENS)]
    offspring1, offspring2 = ga.perform_crossover(parent1, parent2)
    for i in range(len(offspring1)):
        if i < 2:
            assert offspring1[i] == 0
        else:
            assert offspring1[i] == world.maxy
    for i in range(len(offspring2)):
        if i < 2:
            assert offspring2[i] == world.maxy
        else:
            assert offspring2[i] == 0             
    print("Don't forget to change your crossover point back to a random value!")
        
def test_mutation():
    config.MUTATION_RATE = 1
    world = World()
    ga = GA(world)
    individual = [0 for _ in range(config.NUMBER_OF_QUEENS)]    
    mutated = ga.perform_mutation(individual)  
    changes = []
    for i in range(len(mutated)):
        assert mutated[i] != 0