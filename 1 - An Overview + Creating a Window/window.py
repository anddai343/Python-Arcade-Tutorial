import arcade

window = arcade.Window(title="hi") #Creates a window object  
window.center_window()

class gameview(arcade.View):
    def __init__(self) -> None: #__init__ is Python's constructor method. Python doesn't support overloading, but you can achieve a similar affect using default arguments
        #Instance methods (including init) pass the self parameter to perform a function on a specific instance
        super().__init__() #Our game view inherits from Arcade's view class

    def on_draw(self) -> None: #on_update an on_draw are built in Arcade functions called once per frame (60 FPS by default)
        self.clear() #clears the canvas before drawing new contents.

    def on_update(self, delta_time: float): 
        pass

game = gameview() #Instantiates our game view
window.show_view(game) #Shows it on the window
arcade.run() #Launches the game loop