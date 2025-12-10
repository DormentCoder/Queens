from utils import Pose
from graphics import *
import config

class Environment():
    def __init__(self, world, windowName = "World"):
        self.world = world
        self.offset = 10
        self.magnify = 55
        self.cSize = 0.4
        self.oSize = 0.6
        self.pane = GraphWin(windowName, ((2*self.offset)+((self.world.maxx+1)*self.magnify)), ((2*self.offset)+((self.world.maxy+1)*self.magnify)))
        self.pane.setBackground("white")
        self.drawBoundary()
        self.drawGrid()
        self.drawQueens()

    def drawBoundary(self):
        rect = Rectangle(self.convert(0, 0), self.convert(self.world.maxx+1, self.world.maxy+1))
        rect.draw(self.pane)

    def drawGrid(self):
        vLines = []
        for i in range(self.world.maxx+1):
            vLines.append(Line(self.convert(i, 0), self.convert(i, self.world.maxy+1)))
        for line in vLines:
            line.draw(self.pane)
        hLines = []
        for i in range(self.world.maxy + 1):
            hLines.append(Line(self.convert(0, i), self.convert(self.world.maxx+1, i)))
        for line in hLines:
            line.draw(self.pane)

    def drawQueens(self):
        self.queens = []
        for i in range(len(self.world.queen_locations)):
            self.queens.append( Image(self.convert2(self.world.queen_locations[i].x, self.world.queen_locations[i].y), "images/queen.png") ) 
            self.queens[i].draw(self.pane)

    def update(self):
        for q in self.queens: 
            q.undraw()
        self.drawQueens()

    def convert(self, x, y):
        newX = self.offset + (x * self.magnify)
        newY = self.offset + (y * self.magnify)
        return Point(newX, newY)

    def convert2(self, x ,y):
        newX = (self.offset + 0.5*self.magnify) + (x * self.magnify)
        newY = (self.offset + 0.5*self.magnify) + (y * self.magnify)
        return Point(newX, newY)