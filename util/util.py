import json
from enum import Enum
from pyaccsharedmemory import *
from dacite import from_dict, Config
from tkinter import Frame, Widget


castConfig =Config(cast={
    ACC_STATUS: ACC_STATUS,
    ACC_SESSION_TYPE: ACC_SESSION_TYPE,
    ACC_FLAG_TYPE: ACC_FLAG_TYPE,
    ACC_PENALTY_TYPE: ACC_PENALTY_TYPE,
    ACC_TRACK_GRIP_STATUS:ACC_TRACK_GRIP_STATUS,
    ACC_RAIN_INTENSITY:ACC_RAIN_INTENSITY,
    },check_types=False
)


def readSm(path: str) -> list[ACC_map]:
    with open(path, 'r') as file:
        data = json.load(file)
            
    return [from_dict(data_class=ACC_map, data=x, config=castConfig) for x in data]
    
        

def mapValue(x, in_min, in_max, out_min, out_max):
        dividant = (x - in_min) * (out_max - out_min)
        divisor = ((in_max - in_min) + out_min)
        if (divisor == 0):
            if (dividant == 0):
                return out_min
            return out_max
        return dividant / divisor

class SmEncoder(json.JSONEncoder):
    
    def default(self, obj):
        if isinstance(obj, list):
            for item in obj:
                self.encodeSingle(item)
        else:
            return self.encodeSingle(obj)
        
    def encodeSingle(self, sm):
            return {
                "Physics" : self.encodeCustomTypes(sm.Physics),             
                "Graphics" : self.encodeCustomTypes(sm.Graphics),
                "Static" : self.encodeCustomTypes(sm.Static)
                }
        
    def encodeCustomTypes(self, obj):
        raw = vars(obj)
        temp = {}
        for item in raw:
            if issubclass(raw[item].__class__, Enum):
                temp[item] = raw[item].value
            elif issubclass(raw[item].__class__, list):
                a = raw[item]
                temp_list = []
                for i in a:
                    temp_list.append(self.encodeCustomTypes(i))
                temp[item] = temp_list
            elif isinstance(raw[item], Wheels):
                temp[item] = {
                    "front_left" :raw[item].front_left,
                    "front_right" :raw[item].front_right,
                    "rear_left" :raw[item].rear_left,
                    "rear_right" :raw[item].rear_right,       
                    }
            elif isinstance(raw[item], Vector3f):
                temp[item] = {
                    "x" :raw[item].x,
                    "y" :raw[item].y,
                    "z" :raw[item].z,  
                    }
            elif isinstance(raw[item], CarDamage):
                temp[item] = {
                    "front": raw[item].front,
                    "rear": raw[item].rear,
                    "left": raw[item].left,
                    "right": raw[item].right,
                    "center": raw[item].center
                }
            elif isinstance(raw[item], ContactPoint):
                temp[item] = {
                    "front_left": self.encodeVector(raw[item].front_left),
                    "front_right": self.encodeVector(raw[item].front_right),
                    "rear_left": self.encodeVector(raw[item].rear_left),
                    "rear_right": self.encodeVector(raw[item].rear_right)
                }  
            else:
                temp[item] = raw[item]
                
        return temp
    
    def encodeVector(self,vector):
         return {
                "x" :vector.x,
                "y" :vector.y,
                "z" :vector.z  
            }
         
         
class Observer():
    def update(self, sm: ACC_map) -> None:
        pass
    
class TelemetryDTO():
    
    def __init__(self):
        self.track_name:str
        self.car_name:str
        self.track_position = []
        self.car_speed = []
        
         
         
if __name__ == "__main__":
   asd = readSm("../best_lap.txt")
   
   res = []
   
   tel = TelemetryDTO()
   tel.car_name = asd[0].Static.car_model
   tel.track_name = asd[0].Static.track
   for item in asd:
       
       tel.track_position.append(item.Graphics.normalized_car_position)
       tel.car_speed.append(item.Physics.speed_kmh)
   
   print(tel)
  
   with open("try.txt", "w") as f:
       f.write(json.dumps(tel, default=lambda o: o.__dict__))
       f.close()
   
   print(asd[0].Static.track)
   


        