from tkinter import *
from tkinter import ttk
from util.util import *
from pyaccsharedmemory import *

class Tyre(Frame, Observer):
    
    def __init__(self):
        Frame.__init__(self)
        self.sm: ACC_map
        
        self.font_str = 'Helvetica 14 bold'
        
        
        self.width = 700
        self.height = 400
        
        self.config(width=self.width, background="black", height=self.height)
        
        self.fl_temp = self.getLabel("0")
        self.fr_temp = self.getLabel("0")
        self.rl_temp = self.getLabel("0")
        self.rr_temp = self.getLabel("0")
        
        
        self.fl_pressure = self.getLabel("20 psi")
        self.fr_pressure = self.getLabel("20 psi")
        self.rl_pressure = self.getLabel("20 psi")
        self.rr_pressure = self.getLabel("20 psi")
        
        
        
        style = ttk.Style()
        TROUGH_COLOR = 'black'
        BAR_COLOR = 'red'
        ttk.Style().configure("TProgressbar", troughcolor=TROUGH_COLOR, 
                        bordercolor=TROUGH_COLOR, background=BAR_COLOR, lightcolor=BAR_COLOR, 
                        darkcolor=BAR_COLOR)
        
        
        self.progressBar_fl = ttk.Progressbar(self, style="TProgressbar",orient="vertical")
        self.progressBar_fr = ttk.Progressbar(self,orient="vertical")
        self.progressBar_rl = ttk.Progressbar(self,orient="vertical")
        self.progressBar_rr = ttk.Progressbar(self,orient="vertical")
        
        self.fl_temp.grid(row=0, column=0)
        self.fr_temp.grid(row=0, column=3)
        self.rl_temp.grid(row=1, column=0)
        self.rr_temp.grid(row=1, column=3)
        
        self.fl_pressure.grid(row=0, column=2)
        self.fr_pressure.grid(row=0, column=5)
        self.rl_pressure.grid(row=1, column=2)
        self.rr_pressure.grid(row=1, column=5)
        
        self.progressBar_fl.grid(row=0, column=1)
        self.progressBar_fr.grid(row=0, column=4)
        self.progressBar_rl.grid(row=1, column=1)
        self.progressBar_rr.grid(row=1, column=4)
    
    def update(self, sm:ACC_map):
        
        buffer = {"fl": [], "fr": [], }
        
        self.sm = sm
        
        self.fl_temp.config(text=round(sm.Physics.tyre_core_temp.front_left, 2))
        self.fr_temp.config(text=round(sm.Physics.tyre_core_temp.front_right, 2))
        self.rl_temp.config(text=round(sm.Physics.tyre_core_temp.rear_left, 2))
        self.rr_temp.config(text=round(sm.Physics.tyre_core_temp.rear_right, 2))
        
        self.fl_pressure.config(text=f"{round(sm.Physics.slip_angle.front_left * 100, 2)}")
        self.fr_pressure.config(text=f"{round(sm.Physics.slip_angle.front_right * 100, 2)}")
        self.rl_pressure.config(text=f"{round(sm.Physics.slip_angle.rear_left * 100, 2)}")
        self.rr_pressure.config(text=f"{round(sm.Physics.slip_angle.rear_right * 100, 2)}")
        
        
        
        self.progressBar_fl["value"] = mapValue(abs(sm.Physics.slip_angle.front_left) * 100, 0, 15, 0, 100)
        self.progressBar_fr["value"] = mapValue(abs(sm.Physics.slip_angle.front_right) * 100, 0, 15, 0, 100)
        self.progressBar_rl["value"] = mapValue(abs(sm.Physics.slip_angle.rear_left) * 100, 0, 15, 0, 100)
        self.progressBar_rr["value"] = mapValue(abs(sm.Physics.slip_angle.rear_right) * 100, 0, 15, 0, 100)
       
        
        
    
        
    def getLabel(self, text:str) -> Label:
        return Label(self, text=text, font=self.font_str, foreground="green", bg="black")