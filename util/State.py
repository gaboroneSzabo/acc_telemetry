from pyaccsharedmemory import *
from util.util import Observer

class Lap():
    def __init__(self):
        self.ticks: list[ACC_map]
        self.laptime: int
        
    def getPrettyLapTime(self) -> str:
        return self.laptime

class State(Observer):
    
    def __init__(self):
        self.current_lap: list[ACC_map]
        self.last_lap: list[ACC_map]
        self.best_lap: list[ACC_map]
        self.laps: list[Lap]
        self.current_tick: ACC_map
    
    
    def isNewLap(self, sm: ACC_map) -> bool:
        size = len(self.current_lap)
        if size > 2:
            prev_lap = self.current_lap[size - 1]
            current_lap = sm
            return prev_lap.Graphics.completed_lap  != current_lap.Graphics.completed_lap    
        else:
            return False
        
    def putLap(self, sm: ACC_map):
        lap = Lap()
        lap.laptime = sm.Graphics.last_time
        lap.ticks = self.current_lap
    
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
            
    def setBestLap(self):
        self.best_lap.clear()
        for tick in self.current_lap:
            self.best_lap.append(tick)
            
    def update(self, sm: ACC_map):
        self.current_tick = sm
        if self.isNewLap(sm):
            self.putLap()
            if self.isBestLap(sm):
                self.setBestLap(sm)
            self.setLastLap()    
            self.current_lap.clear()
        self.current_lap.append(sm)
        
    def getNormalizedValueOf(self, lap: int, value: str):
        car_pos = self.current_tick.Graphics.normalized_car_position
        value = min(self.laps[lap].ticks, key=lambda x:abs(x.Graphics.normalized_car_position-car_pos)).Physics[value]
        return value