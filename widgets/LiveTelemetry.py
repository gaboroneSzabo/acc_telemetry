from pyaccsharedmemory import ACC_map
from tkinter import Frame, Label, Canvas, ttk
import json
from util.util import *
import math
import os


class LiveTelemetry(Frame, Observer):
    
    
    def setCanvas(self, value):
        #value = math.floor(value)
        mapped_value = mapValue(value, 0, 300, 0, 400)
        bg_color = self["background"]
        if (value > 0):
            self.canvas.delete("all")
            self.canvas.create_rectangle(400, 0, 400 + mapped_value, 50, fill='green')
        else:
        #if (self.last_mapped != mapped_value): 
            self.canvas.delete("all")
            self.canvas.create_rectangle(400, 0, 400 + mapped_value, 50, fill='red')
        self.last_mapped = mapped_value
    
    def __init__(self):
        
        Frame.__init__(self)    
        
        self.best_lap_string = Label(self, text="null")
        self.best_lap_string.grid(column=6, row=0)
        
        self.config(bg="purple")
        
        self.speed = Label(self, text='0')
        self.speed_last_lap = Label(self, text='100')
        self.speed_diff = Label(self, text='diff', bg="black", font='Helvetica 40 bold', borderwidth=0)
        
        self.canvas = Canvas(self, width=800, height=50) 
        
        self.speed.config(font=("Courier", 20))
        #self.speed_diff.config(font=("Courier", 40))
        
        #self.speed.grid(column=0, row=0, padx= 40)
        #self.speed_last_lap.grid(column=0, row=1)
        self.speed_diff.grid(column=0, row=2)
        
        
        #self.canvas.grid(column=0, row=3)
        
        
        self.current_lap: list[ACC_map] = []
        self.best_lap: list[ACC_map] = []
        self.last_lap: list[ACC_map] = []
        self.current_tick:ACC_map
        #self.readBestLap()
        
    def updateLabels(self, sm: ACC_map):
        self.speed.config(text= "{:06.2f}".format(sm.Physics.speed_kmh))
        self.speed_last_lap.config(text= "{:06.2f}".format(self.get_best_lap_speed())  )        
        diff = float(self.speed["text"]) - float(self.speed_last_lap["text"])
        #self.speed_diff.config(text= "{:06.2f}".format(diff))
        
        self.setSpeedDiff(diff)
        
        
        
       # self.setCanvas(sm.Physics.speed_kmh - self.get_best_lap_speed())
    
    def update(self, sm: ACC_map):
        self.current_tick = sm
        self.updateLabels(sm)
        if self.isNewLap(sm):
            if self.isBestLap(sm):
                self.setBestLap(sm)
                #self.saveBestLap()
            self.setLastLap()    
            self.current_lap.clear()
        self.current_lap.append(sm)
            
            
    def setSpeedDiff(self, speed: float):
        if (speed >= 0 ):
            color = "green"
        else:
            color = "red"    
        self.speed_diff.config(text="{:06.2f}".format(speed), fg=color)
        pass
        
       
            
    def get_best_lap_speed(self)-> float:
        car_pos = self.current_tick.Graphics.normalized_car_position
        if len(self.best_lap) > 0:
            value = min(self.best_lap, key=lambda x:abs(x.Graphics.normalized_car_position-car_pos)).Physics.speed_kmh
            return value
        return 0
            
    def isNewLap(self, sm: ACC_map) -> bool:
        size = len(self.current_lap)
        if size > 2:
            prev_lap = self.current_lap[size - 1]
            current_lap = sm
            return prev_lap.Graphics.completed_lap  != current_lap.Graphics.completed_lap    
        else:
            return False
    
    def setLastLap(self):
        self.last_lap.clear()
        for tick in self.current_lap:
            self.last_lap.append(tick)
            
            
    def isBestLap(self, sm: ACC_map) -> bool:
        if len(self.best_lap) == 0:
            return True
        if (self.current_lap[0].Graphics.best_time > sm.Graphics.best_time and self.current_lap[0].Graphics.is_valid_lap):
            return True
        return False
            
    def setBestLap(self,sm: ACC_map):
        self.best_lap.clear()
        self.best_lap_string.config(text=sm.Graphics.last_time_str)
        for tick in self.current_lap:
            self.best_lap.append(tick)
                
    def saveBestLap(self):
        '''car_id = self.best_lap[0].Static.car_model        
        track_name = self.best_lap[0].Static.track
        path = f"./{car_id}/{track_name}"
        if not os.path.exists(path):
            os.makedirs(path)'''
    
        
        print(f"history length: {len(self.current_lap)} best length: {len(self.best_lap)} last length: {len(self.last_lap)}")
        f = open(f"./{car_id}/{track_name}/best.txt", "w")
        json_string = json.dumps(cls=SmEncoder, obj=self.best_lap)
        f.write(json_string)
        f.close()
        
    def readBestLap(self):
        self.best_lap = readSm("./best_lap.txt")
        
    
        