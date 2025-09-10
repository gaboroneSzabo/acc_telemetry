from tkinter import Frame, Label, Widget
from pyaccsharedmemory import ACC_map
from util.util import Observer
import math

class LabelLapData(Widget):
    
    def __init__(self, master=None, cnf={}, **kw):
        
        Widget.__init__(self, master, 'label', cnf, kw)
        
        self.font_str = 'Helvetica 14 bold'
        self.config(bg="black", font=self.font_str, fg="green")

class LapData(Frame, Observer):
    
    def __init__(self):
        Frame.__init__(self)
        
       
        
        self.config(bg = "black")
        
        self.width = 700
        self.height = 400
        
        self.config(width=self.width)
        
       
        
        self.current = LabelLapData(self, text="00:00.000", bg="black")
        self.current.grid(column=0, row=0)
        
        self.delta = LabelLapData(self, text="+0.0")
        self.delta.grid(column=1, row=0)
        
        
        self.best_name = LabelLapData(self, text="best")
        self.best_name.grid(column=0, row=1)
        
        
        self.best = LabelLapData(self,text="00:00.000")
        self.best.grid(column=1, row=1)
        
        self.last_name = LabelLapData(self, text="last")
        self.last = LabelLapData(self,text="00:00.000")
        self.last_name.grid(column=0, row=2)
        self.last.grid(column=1, row=2)
        
        self.pred_name = LabelLapData(self, text="pred")
        self.pred = LabelLapData(self,text="00:00.000")
        self.pred_name.grid(column=0, row=3)
        self.pred.grid(column=1, row=3)
        
        
        self.lap = LabelLapData(self, text ="0 laps")
        self.lap.grid(column=3, row=1)
        

        
    def update(self, sm: ACC_map):
        
        self.best["text"] = sm.Graphics.best_time_str
        self.last["text"] = sm.Graphics.last_time_str
        
        
        seconds_raw = sm.Graphics.best_time + sm.Graphics.delta_lap_time
        
        seconds = int(seconds_raw / 1000) % 60
        mins = math.floor(int(seconds_raw / 1000) / 60)
        delta_string = f"{mins}:{seconds}.{seconds_raw % 1000}"
       
        
        self.pred["text"] = delta_string
        
        
        self.lap["text"] = f"{sm.Graphics.completed_lap} laps" 
        
        self.delta["text"] = sm.Graphics.delta_lap_time_str
        
        self.current["text"] = sm.Graphics.current_time_str