import arcade
from pathlib import Path

window = arcade.Window(title="hi")
window.center_window()

assets_path = Path(__file__).parent.resolve() / Path("assets") 
images_path = Path(__file__).parent.resolve() / Path("assets/images")
sounds_path = Path(__file__).parent.resolve() / Path("assets/sounds")

arcade.resources.add_resource_handle("assets", assets_path)
arcade.resources.add_resource_handle("images", images_path)
arcade.resources.add_resource_handle("sounds", sounds_path)

class Player(arcade.Sprite):
    def __init__(self, x: float, y: float, texture_list: list[arcade.Texture]):
        super().__init__(texture_list[0], center_x = x, center_y = y, scale=0.3)
        self.texture_list = texture_list
        self.frame = 0

        self.time_elapsed = 0
        self.FRAMERATE = 1/30

        self.moving = False

        self.directions = {'down': False, 'left': False, 'right': False, 'up': False}

        self.SPEED = 200
        
        self.initial_direction = -1

        self.initial_scale = self.initial_direction * self.scale_x

        self.bg_music = arcade.load_sound(":sounds:/rainbowroute.mp3")
        arcade.play_sound(self.bg_music, volume=1, loop = True)

    def update(self, delta_time: float = 1/60, *args, **kwargs) -> None:
        self.moving = False
        for v in self.directions.values():
            if v:
                self.moving = True
                break

        if self.moving: #frame logic: incrementing movement frames, then looping back after the last frame.
            if self.frame < len(self.texture_list):
                self.texture = self.texture_list[self.frame]
                self.frame += 1
            else:
                self.frame = 0
                self.texture = self.texture_list[self.frame]
        else:
            #if not moving, switch to idle frame
            self.texture = self.texture_list[0]
        self.movement(delta_time)

    def movement(self, delta_time: float):
        #easy movement (no acceleration)
        if self.directions['up']:
            self.center_y += self.SPEED * delta_time
        if self.directions['right']:
            self.center_x += self.SPEED * delta_time
            self.scale_x = self.initial_scale
        if self.directions['left']:
            self.center_x -= self.SPEED * delta_time
            self.scale_x = -self.initial_scale
        if self.directions['down']:
            self.center_y -= self.SPEED * delta_time

class NPC(arcade.Sprite):
    def __init__(self, img: str, scale: float, message: str, x: float = 0, y: float = 0,):
        super().__init__(path_or_texture = img, scale = scale, center_x=x, center_y=y)
        self.message = message
        #NPC's in this project are just sprite with a message property that displays as text when colliding with the player
            
class gameview(arcade.View):
    def __init__(self) -> None:
        super().__init__()

        self.player_list = arcade.SpriteList()
        self.npc_list = arcade.SpriteList(use_spatial_hash=True)

        self.bg_img = arcade.Sprite(r":images:\grassy plain.png" ,scale=2)
        self.bg_img.position = self.center

        luigi_img = r":images:\luigi.png" #Using assets handle
        self.luigi = NPC(luigi_img, scale = 0.05, message="Hey bro!")
        self.luigi.position = self.center_x/2, self.center_y
        self.npc_list.append(self.luigi)

        bowser_img = r":images:\bowser.png" 
        self.bowser = NPC(bowser_img, scale = 0.5, message="sup")
        self.bowser.position = 3*self.center_x/2, self.center_y + 100
        self.npc_list.append(self.bowser)

        paper_mario_sheet = arcade.load_spritesheet(r":images:\paper mario.png") #Using images handle
        mario_texture_list = paper_mario_sheet.get_texture_grid((1024.0/6, 2498.0/11), columns=6, count=62)
        self.mario = Player(self.center_x, self.center_y, mario_texture_list)
        self.player_list.append(self.mario)

        self.cappy = arcade.Sprite(":images:/cappy.png", scale = 0.1)
        self.cappy.position = self.width - 100, self.height - 50

        self.camera = arcade.Camera2D()
        self.static_camera = arcade.Camera2D()

        self.text_toggle = False
        
        #x/y bound you want plus half a screen so it doesnt scroll over, the bg image (sucks I know) is 1920x1080
        self.camera_bounds = arcade.LRBT(
            -self.bg_img.width/2 + self.width,
            self.bg_img.width/2, 
            -self.bg_img.height/2 + self.height,
            self.bg_img.height/2
        ) 

    def on_draw(self) -> None:
        self.clear()
        self.camera.use()
        arcade.draw_sprite(self.bg_img)
        self.npc_list.draw()
        self.player_list.draw()
        npc_hitlist = arcade.check_for_collision_with_list(self.mario, self.npc_list)
        for npc in npc_hitlist:
            arcade.draw_text(npc.message, npc.center_x - 35, npc.center_y - 50, arcade.color.WHITE, 15)
        self.static_camera.use()
        arcade.draw_sprite(self.cappy)
        if self.text_toggle:
            arcade.draw_text("Hey mario! Let's go find some moons.", 325, self.height - 50, arcade.color.WHITE, 30)

    def on_update(self, delta_time: float):
        self.player_list.update()
        self.npc_list.update()
        self.pan(0.1)
        #self.camera.position = self.mario.position

    def on_key_press(self, symbol, modifiers):
        if symbol == arcade.key.UP:
            self.mario.directions['up'] = True
        if symbol == arcade.key.RIGHT:
            self.mario.directions['right'] = True
        if symbol == arcade.key.LEFT:
            self.mario.directions['left'] = True
        if symbol == arcade.key.DOWN:
            self.mario.directions['down'] = True

    def on_key_release(self, symbol, modifiers):
        if symbol == arcade.key.UP:
            self.mario.directions['up'] = False
        if symbol == arcade.key.RIGHT:
            self.mario.directions['right'] = False
        if symbol == arcade.key.LEFT:
            self.mario.directions['left'] = False
        if symbol == arcade.key.DOWN:
            self.mario.directions['down'] = False

    def pan(self, speed: float = 1.0):
        self.camera.position = arcade.math.smerp_2d(
            self.camera.position, 
            self.mario.position, 
            self.window.delta_time,
            speed)
        self.camera.position = arcade.camera.grips.constrain_xy(
            self.camera.view_data,
            self.camera_bounds
        )

    def on_mouse_press(self, x, y, button, modifiers):
        if button == arcade.MOUSE_BUTTON_LEFT:
            if self.cappy.collides_with_point((x,y)):
                self.text_toggle = not self.text_toggle

    def on_mouse_motion(self, x:int, y:int, dx: int, dy:int) -> bool | None:
        if self.cappy.collides_with_point((x,y)):
            self.cappy.scale = 0.12
        else:
            self.cappy.scale = 0.1
                    
game = gameview()
window.show_view(game)
arcade.run()