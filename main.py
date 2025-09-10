import tkinter as tk
from tkinter import ttk
from tkinter import *
import time
import threading
from pyaccsharedmemory import *
import math
from widgets.ProgressFrame import ProgressFrame
from widgets.PedalCanvas import PedalCanvas
from widgets.LapData import LapData
from widgets.ChooseMenu import ChooseMenu
from widgets.Tyre import Tyre
from util.cars import stats
import json
from util.util import *
from util.State import State
from widgets.LiveTelemetry import LiveTelemetry

before_click = {"x" : 0, "y" :0}
hold = False


observers: list[Observer] = []
root = tk.Tk()
root.title("Progressbar Example")

root.config(bg = "purple")

root.wm_attributes('-transparentcolor', root['bg'])

root.attributes('-fullscreen',True)

menu = ChooseMenu()
#menu.pack()

root.overrideredirect(True)
#state = State()
#observers.append(state)

#tyre = Tyre()
#observers.append(tyre)

#tyre.place(x = 300, y = 800)

#pedal = PedalCanvas()
#observers.append(pedal)
#pedal.place(x=800, y=750)

tyre = Tyre()
observers.append(tyre)

tyre.place(x = 800, y = 200)



lapdata = LapData()
observers.append(lapdata)

print(lapdata.size)



lapdata.place(x=0, y=0)
lapdata.place(x= 100, y=0)

frame = ProgressFrame()
observers.append(frame)

telemetry = LiveTelemetry()
observers.append(telemetry)

#telemetry.grid(column=1, row=0, padx=(1920 / 2) - 400, ipady=300)
telemetry.place(x=(1920/2) - (100/2), y=100)

label = Label(root)
label.pack()
#root.bind("<Motion>", lambda event: moveObject(event))

root.bind("<Key>", lambda event: closeByKey(event))

#root.bind("<Button>", lambda event: print(event))
#root.bind("<Enter>", lambda event: print(event))
#root.bind("<ButtonRelease>", lambda event: print(event))

button = Button(text=exit)
button.pack()
         



action = False
tick = 30

def moveObject(event: Event):
    label.configure(text=f"{event.x}, {event.y}")
    #lapdata.place(x=event.x, y=event.y)

def closeByKey(event):
    if(event.char == "q"):
        closeTelemetry()


def main():
    
    start_progress()
    root.attributes('-topmost', True)
    root.protocol('WM_DELETE_WINDOW', closeTelemetry)  # root is your root window
    
    root.mainloop()


def closeTelemetry():
    global action 
    action = False
    root.after(100, root.destroy)
    
def progress():
    global action
    asm = accSharedMemory()
    
    while action:
        
            time.sleep(1 / tick)
           
            sm = asm.read_shared_memory()
            if sm != None:
                if (sm.Graphics.status == ACC_STATUS.ACC_LIVE):
                    root.attributes('-alpha', 1)
                    update(sm)    
                else:
                    root.attributes('-alpha', 0)                
    asm.close()
        
def readBestLap():
    f = open("best_lap.txt", "r")
    print()

def start_progress():
    global action
    action = not action
    if (action):
        t1 = threading.Thread(target=lambda: progress())
        t1.start()

def update(sm: ACC_map):
    for observer in observers:
        observer.update(sm)

if __name__ == "__main__":
    main()
