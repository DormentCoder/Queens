from world import World
from GA  import GA
from environment import Environment
import random
import config
import utils
import time

def displayGAIndividual(individual, name):    
    gameWorld = World()
    gameWorld.updateWorld(individual, -1)
    display = Environment(gameWorld, name)   
    print(individual)
    ga = GA(gameWorld)
    print(ga.calculateFitness(individual))

gameWorld = World()
ga = GA(gameWorld)
display = Environment(gameWorld)
display.update()
time.sleep(1)
if config.DISPLAY_BEST_AFTER_EACH_GENERATION:
    for i in range(config.NUMBER_OF_GENERATIONS):
        best_individual, best_fitness = ga.make_move()
        gameWorld.update_world(best_individual, best_fitness)
        display.update()
        time.sleep(1)
else:
    result = None
    for i in range(config.NUMBER_OF_GENERATIONS):
        best_individual, best_fitness = ga.make_move()
    gameWorld.update_world(best_individual, best_fitness)
    display.update()

print("GA finished.")   
input("Press the Enter key to end game. ")