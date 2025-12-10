import world
import random
import config
import utils
from numpy.random import randint # https://numpy.org/doc/stable/reference/random/generated/numpy.random.randint.html
from numpy.random import rand    # https://numpy.org/doc/stable/reference/random/generated/numpy.random.rand.html

class GA():
    def __init__(self, world):
        self.world = world
        self.population = [randint(0, config.NUMBER_OF_LOCATIONS, config.NUMBER_OF_QUEENS).tolist() for _ in range(config.POPULATION_SIZE)]
        self.fitnesses = []
        self.best_fitness = -1
        self.best_individual = None
        self.calculate_fitness_of_population()
        
    def make_move(self):
        children = []
        for i in range(0, len(self.population), 2):
            parent1 = self.perform_tournament_selection() 
            parent2 = self.perform_tournament_selection() 
            child1, child2 = self.perform_crossover(parent1, parent2)  
            child1 = self.perform_mutation(child1)    
            child2 = self.perform_mutation(child2)       
            children.append(child1)
            children.append(child2)
        self.population = children
        self.calculate_fitness_of_population()
        return (self.best_individual, self.best_fitness)       
         
    def perform_tournament_selection(self, k=3):
        individuals_indexes = random.sample(range(0, len(self.population)), k)
        selected_index = individuals_indexes[0]
        if k > 1:
            for index in individuals_indexes[1:]:
                if self.fitnesses[index] < self.fitnesses[selected_index]:
                    selected_index = index
        return self.population[selected_index]
        
    def perform_crossover(self, parent1, parent2):    
        if rand() < config.CROSSOVER_RATE:
            print("perform crossover")
            pt = randint(1, len(parent1)-1)
            child1 = parent1[:pt] + parent2[pt:]
            child2 = parent2[:pt] + parent1[pt:]
            return [child1, child2]
        else:
            return [parent1.copy(), parent2.copy()]
                          
    def perform_mutation(self, individual):
        for i in range(len(individual)):
            if rand() < config.MUTATION_RATE:
                print("mutating")
                loc = randint(0, config.NUMBER_OF_LOCATIONS)
                while loc == individual[i]: 
                    loc = randint(0, config.NUMBER_OF_LOCATIONS)
                individual[i] = loc
        return individual  
        
    def calculate_fitness_of_population(self):
        self.fitnesses = [self.calculate_fitness(i) for i in self.population]		
        for i in range(len(self.population)):
            if ((self.best_individual == None) or (self.fitnesses[i] < self.best_fitness)):
                self.best_fitness = self.fitnesses[i]
                self.best_individual = self.population[i]
        
    def calculate_fitness(self, individual):
        total = 0
        for i in range(len(individual)):
            agent = utils.Pose(i, individual[i])
            for j in range(i+1, len(individual)):
                agent2 = utils.Pose(j, individual[j])
                if self.is_colunm_collision(agent, agent2) or self.is_row_collision(agent, agent2) or self.is_diagonal_collision(agent, agent2):
                    total = total + 1
        return total           
            
    def is_colunm_collision(self, pose1, pose2):
        return (pose1.y == pose2.y)
    
    def is_row_collision(self, pose1, pose2):
        return (pose1.x == pose2.x)
    
    def is_diagonal_collision(self, pose1, pose2):         
        return (abs(pose1.x - pose2.x) == abs(pose1.y - pose2.y))