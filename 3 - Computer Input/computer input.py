import arcade

window = arcade.Window(title="hi")
window.center_window()

class gameview(arcade.View):
    def __init__(self) -> None:
        super().__init__()
        #As you'll see later, sprites have their own position instance variables. But for now, we need to keep track of the shape's position using our own.
        self.circle_x = self.center_x
        self.circle_y = self.center_y
        self.circle_color = (255,255,255)

        self.RADIUS = 50
        self.xv = 0 #This part is optional - my version makes the circle accelerate and slow down from friction, which is why I'll need to track velocity as well.
        self.yv = 0
        self.SPEED = 50
        self.FRICTION = 0.9
        self.directions = {'left': False, 'right': False, 'down': False, 'up': False} #I'll explain why we need this in the on_key_press method
        self.following_mouse = False

        self.button = arcade.SpriteCircle(25, (0,255,255), center_x = 960, center_y = 540) #Don't worry too much about this yet. A sprite circle is just a circle sprite (:P) that inherits useful sprite properties.
        self.toggle = False

        #There's also a cursor that follows the mouse around.
        self.cursor_x = self.center_x
        self.cursor_y = self.center_y
        self.cursor_color = (255,255,255)


    def on_draw(self) -> None:
        self.clear()
        arcade.draw_sprite(self.button)
        arcade.draw_circle_filled(self.circle_x, self.circle_y, self.RADIUS, self.circle_color) #Every update to our position variables is reflected on and visible in on draw.
        arcade.draw_circle_outline(self.cursor_x, self.cursor_y, 20, self.cursor_color)
        arcade.draw_text(f"x: {int(self.circle_x)} y: {int(self.circle_y)}", 10, 700, arcade.color.WHITE, 20) #I'd recommend using draw text sparingly and only for debugging, though sometimes I use them for in-game text out of convenience :P
        if self.toggle:
            arcade.draw_text("sup", 1200, 700, arcade.color.CYAN, 20)

    def on_key_press(self, symbol: int, modifiers: int) -> None: #symbol: the key you're pressing   modifiers: modifier keys like shift, alt, etc.
        #on_key_press is a built-in method that tracks what keys you press. However, it only tracks if you pressed it once, not if you hold it.
        #Since movement keys are held, we need to track whether the arrow keys are being held down using a dictionary. So if a key is pressed, we set the corresponding dictionary entry to true.
        #This is only the first half of the picture - see on_key_release.
        if symbol == arcade.key.LEFT:
            self.directions['left'] = True 
        if symbol == arcade.key.RIGHT:
            self.directions['right'] = True
        if symbol == arcade.key.UP:
            self.directions['up'] = True
        if symbol == arcade.key.DOWN:
            self.directions['down'] = True

        if modifiers & arcade.key.MOD_SHIFT and symbol == arcade.key.C: #bitwise AND    MOD_SHIFT IS 1, MOD_CTRL IS 10, MOD_ALT IS 100
            if self.circle_color == (255,255,255):
                self.circle_color = (0,255,0)
            elif self.circle_color == (0,255,0):
                self.circle_color = (255, 255, 255)
        if modifiers & arcade.key.MOD_CTRL and modifiers & arcade.key.MOD_ALT and symbol == arcade.key.C: 
            if self.cursor_color == (255,255,255):
                self.cursor_color = (0,255,0)
            elif self.cursor_color == (0,255,0):
                self.cursor_color = (255, 255, 255)
        #modifiers is a bitfield - and activating different modifer arcade keys changes their corresponding bits to 1. So when you bitwise and and the corresponding bit is 1 you get a nonzero number. The reverse is also true.


    def on_key_release(self, symbol: int, modifiers: int) -> None:
        #Of course, we also need to know when the movement keys are no longer being held. The format for on_key_release is very similar, so you can mostly copy and paste syntax from on key press.
        #Once it detects a release in a key, you can simply set the dictionary entry back to false to indicate that its no longer being held down.
        if symbol == arcade.key.LEFT:
            self.directions['left'] = False
        if symbol == arcade.key.RIGHT:
            self.directions['right'] = False
        if symbol == arcade.key.UP:
            self.directions['up'] = False
        if symbol == arcade.key.DOWN:
            self.directions['down'] = False

    def on_mouse_motion(self, x:int, y:int, dx: int, dy:int) -> bool | None:
        #Causes the cursor to follow the mosue.
        self.cursor_x = x
        self.cursor_y = y

    def on_mouse_press(self, x:int, y:int, button:int, modifiers:int):
        if button == arcade.MOUSE_BUTTON_LEFT:
            self.following_mouse = True #Causes the circle to follow the mouse - check on_update
            if self.button.collides_with_point((x,y)): #easy button code - collides with point is a simple function that checks if a sprite intersects with a point
                self.toggle = not self.toggle
        if button == arcade.MOUSE_BUTTON_RIGHT:
            self.circle_x = x #Causes the circle to go to - but not follow - the mouse
            self.circle_y = y

    def on_mouse_release(self, x, y, button, modifiers):
        #Stops following after no longer left clicking
        if button == arcade.MOUSE_BUTTON_LEFT:
            self.following_mouse = False


       
    def on_update(self, delta_time: float):
        if self.following_mouse:
            self.circle_x = self.cursor_x
            self.circle_y = self.cursor_y
            #The circle follows the mouse after left clicking
        self.xv *= self.FRICTION #This causes deceleration when not holding any keys and (inadvertently) causes terminal velocity as well
        self.yv *= self.FRICTION
        self.circle_x += self.xv * delta_time #This is what enables it to accelerate
        self.circle_y += self.yv * delta_time
        #We can then check the dictionary to check which keys are being held down. From that, basic movement.
        if self.directions['left']:
            self.xv -= self.SPEED
        if self.directions['right']:
            self.xv += self.SPEED
        if self.directions['down']:
            self.yv -= self.SPEED
        if self.directions['up']:
            self.yv += self.SPEED

game = gameview()
window.show_view(game)
arcade.run()