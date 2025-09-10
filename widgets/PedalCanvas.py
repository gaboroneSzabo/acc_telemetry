from tkinter import *
from util.util import *

class PedalCanvas(Frame, Observer):
    
    def __init__(self):
        Frame.__init__(self)
        
        self.width = 400
        self.height = 200
        
        self.buffer = []
        for i in range(0, int(self.width / 10)):
            self.buffer.append(10)
        self.canvas = Canvas(self, width=self.width, height=self.height)
        self.canvas.grid(column=0, row=10)
        
    def addValue(self, value):
        self.canvas.delete("all")
        self.buffer.pop(0)
        self.buffer.append(self.mapValue(1 - value, 0, 1, 10, 190))
        
        j = 0
        for i in range(1, len(self.buffer) - 1):
            first = self.buffer[i - 1]
            second = self.buffer[i]
            self.canvas.create_line(j, first, j + 10, second)
            j +=10
    
    def update(self, sm: ACC_map):
        
        value = sm.Physics.gas
        
        self.canvas.delete("all")
        self.buffer.pop(0)
        self.buffer.append(self.mapValue(1 - value, 0, 1, 10, 190))
        
        j = 0
        for i in range(1, len(self.buffer) - 1):
            first = self.buffer[i - 1]
            second = self.buffer[i]
            self.canvas.create_line(j, first, j + 10, second)
            j +=10
        
        return super().update()    
            
    def mapValue(self, x, in_min, in_max, out_min, out_max):
        return (x - in_min) * (out_max - out_min) / (in_max - in_min) + out_min