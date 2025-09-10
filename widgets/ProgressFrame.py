from tkinter import *
from tkinter import ttk
from pyaccsharedmemory import ACC_map
from util.util import *

class ProgressFrame(Toplevel, Observer):
    
    
    
           
    
    def __init__(self):
        
        Toplevel.__init__(self)
        
        self.overrideredirect(True)
        
        self.attributes('-alpha', 0)
        
        self.geometry('%dx%d+%d+%d' % (800, 100, 1920-1000, 0))    
        self.FLMAX = 0
        self.FRMAX = 0
        self.RRMAX = 0
        self.RLMAX = 0
        
        
        
        self.FrontLeft = ttk.Progressbar(self, orient="horizontal", length=400, mode="determinate")
        self.FrontRight = ttk.Progressbar(self, orient="horizontal", length=400, mode="determinate")
        self.RearLeft = ttk.Progressbar(self, orient="horizontal", length=400, mode="determinate")
        self.RearRight = ttk.Progressbar(self, orient="horizontal", length=400, mode="determinate")
        
        self.FrontLeft.grid(column=0, row=0)
        self.FrontRight.grid(column=1, row=0)
        self.RearLeft.grid(column=0, row=1)
        self.RearRight.grid(column=1, row=1)
        
        self.value_label = Label(self, text='0')
        self.fr_label = Label(self, text='0')
        self.rl_label = Label(self, text='0')
        self.rr_label = Label(self, text='0')


        self.value_label.grid(column=0, row=0)
        self.fr_label.grid(column=1, row=0)

        self.rl_label.grid(column=0, row=1)

        self.rr_label.grid(column=1, row=1)
        
    def setFrontLeft(self, value):
        if (value > self.FLMAX):
            self.FLMAX = value
        mappedValue = self.mapValue(value, 0, self.FLMAX, 0, 100)
        self.FrontLeft['value'] = str(round(mappedValue, 0))
        
    def setFrontRight(self, value):
        if (value > self.FRMAX):
            self.FRMAX = value
        mappedValue = self.mapValue(value, 0, self.FRMAX, 0, 100)
        self.FrontRight['value'] = str(round(mappedValue, 0))
        
    def setRearLeft(self, value):
        if (value > self.RLMAX):
            self.RLMAX = value
        mappedValue = self.mapValue(value, 0, self.RLMAX, 0, 100)
        self.RearLeft['value'] = str(round(mappedValue, 0))
        
    def setRearRight(self, value):
        if (value > self.RRMAX):
            self.RRMAX = value
        mappedValue = self.mapValue(value, 0, self.RRMAX, 0, 100)
        self.RearRight['value'] = str(round(mappedValue, 0))  
       

    def update(self, sm: ACC_map):
        fl = sm.Physics.suspension_travel.front_left
        fr = sm.Physics.suspension_travel.front_right 
        rl = sm.Physics.suspension_travel.rear_left 
        rr = sm.Physics.suspension_travel.rear_right 
                            
        self.setFrontRight(fr)
        self.setFrontLeft(fl)
        self.setRearLeft(rl)
        self.setRearRight(rr)    
        
    def mapValue(self, x, in_min, in_max, out_min, out_max):
        divisor = ((in_max - in_min) + out_min)
        if (divisor == 0):
            return 0
        return (x - in_min) * (out_max - out_min) / divisor
    
        