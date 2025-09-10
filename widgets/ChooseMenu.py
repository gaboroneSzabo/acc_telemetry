from tkinter import *

from pyaccsharedmemory import *

class ChooseMenu(Frame):
    
    def __init__(self):
        Frame.__init__(self)
        
        
        self.options = [x for x in PhysicsMap.__annotations__]
        
        self.clicked = StringVar() 
  
        # initial menu text 
        #self.clicked.set( "ddddddd" )
        
        self.drop = OptionMenu(self, self.clicked, *self.options)
        
        # Create Label 
        self.label = Label( self , text = " " ) 
        self.label.pack() 
        
        self.button = Button( self , text = "select" , command = self.buttonClicked()).pack()
        self.drop.pack()
        
    def buttonClicked(self):
        self.label.config = self.clicked.get()
  
        
        
        
        
        
if __name__ == "__main__":
    OptionMenu()
    