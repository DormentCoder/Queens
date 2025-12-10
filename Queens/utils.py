import random
import math
from enum import Enum

class State(Enum):
    PLAY = 0
    FINISHED  = 1

class Pose():
    x = 0
    y = 0 
    def __init__(self, *args): 
        if len(args) > 1:
            self.x = args[0]
            self.y = args[1]
        
    def print(self):
        print('[', self.x, ',', self.y, ']')
        
    def __repr__(self):
        return f"<Pose x:{self.x} y:{self.y}>"
            
    def __str__(self):
        return f"[{self.x},{self.y}]"
        
    def __eq__(self, other):
        """Overrides the default implementation"""
        if isinstance(other, Pose):
            return (self.x == other.x and self.y == other.y)
        return False

def sameLocation(pose1, pose2):
    return pose1 == pose2

def ltPose(pose):
    origin = Pose()
    return separation(pose, origin)
    
def separation(pose1, pose2):
    return math.sqrt((pose1.x - pose2.x) ** 2 + (pose1.y - pose2.y) ** 2)

def checkBounds(max, dimension):
    if (dimension > max):
        dimension = max
    if (dimension < 0):
        dimension = 0
    return dimension

def pickRandomPose(x, y):
    p = Pose()
    p.x = random.randint(0, x)
    p.y = random.randint(0, y)
    return p

def pickUniquePose(x, y, taken):
    uniqueChoice = False
    while(not uniqueChoice):
        candidatePose = pickRandomPose(x, y)
        if not containedIn(candidatePose, taken):
            uniqueChoice = True
    return candidatePose

def containedIn(pose, poseList):
    return pose in poseList