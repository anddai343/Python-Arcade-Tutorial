import arcade

window = arcade.Window(title="hi")
window.center_window()

class gameview(arcade.View):
    def __init__(self) -> None:
        super().__init__()

        #Second method: use Arcade's ShapeElementList, preload all the shapes you want to draw into the list, then batch draw all the shapes at once using the shapelist's draw function.
        #This is significantly faster than hundreds of individual calls and is the recommended method, as the function is highly optimized so the GPU doesn't have to make multiple passes before displaying the shapes on the screen.
        self.shapeList = arcade.shape_list.ShapeElementList()

        #circle
        self.shapeList.append(arcade.shape_list.create_ellipse_filled(200, 200, 200, 200, (255, 255, 0)))
        self.shapeList.append(arcade.shape_list.create_ellipse_outline(300, 300, 100, 100, (255, 255, 0)))

        #rectangle
        self.shapeList.append(arcade.shape_list.create_rectangle_filled(500, 500, 200, 200, (255, 255, 0)))
        self.shapeList.append(arcade.shape_list.create_rectangle_outline(500, 0, 400, 200, (255, 255, 0), 5))

        #line
        self.shapeList.append(arcade.shape_list.create_line(800, 250, 900, 350, (255, 255, 0), 5))
        
    def on_draw(self) -> None:
        self.clear()
        #First method: use arcade's built in draw functions for primitive shapes. It definitely works if you aren't working with a ton of shapes, and has some shapes exclusive to those functions,
        #but if there's a lot of them that need to be drawn on the screen it can get slow really fast.
        arcade.draw_line(1000, 640, 1200, 720, (0, 255, 0), 10)
        arcade.draw_ellipse_filled(1200, 300, 100, 100, (0, 255, 0))
        arcade.draw_lbwh_rectangle_outline(700, 100, 100, 100, (0, 255, 0), 5)
        #Shapelist enables you to draw all of them at once with a single function call.
        self.shapeList.draw()

game = gameview()
window.show_view(game)
arcade.run()