import random
import config
import utils
from utils import Pose
from utils import State

class World():
    def __init__(self):
        self.maxx = config.WORLD_LENGTH - 1
        self.maxy = config.WORLD_BREADTH - 1
        self.location_list = []    
        self.queen_locations = []
        for i in range(config.NUMBER_OF_QUEENS):
            loc = utils.Pose(i, random.randint(0, self.maxy))
            self.queen_locations.append(loc)
            self.location_list.append(loc)
        self.status = State.PLAY

    def get_queen_locations(self):
        return self.queen_locations

    def update_world(self, individual, fitness):
        print("fitness of displayed solution: ", fitness)
        for i in range(len(individual)): 
            self.queen_locations[i] = utils.Pose(i, individual[i])