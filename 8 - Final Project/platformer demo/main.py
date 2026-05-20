import arcade
import player
from pathlib import Path
from enemies import *
import random

window = arcade.Window(title="hi")
window.center_window()

assets_path = Path(__file__).parent.resolve() / Path("assets") #retrieves the global path of the parent directory (outside project dir) then joins it with assets to get the assets path

arcade.resources.add_resource_handle("assets", assets_path)

CAMERA_PAN_SPEED = 0.1
GRID_PIXEL_SIZE = 128

class GameScene(arcade.Scene):
    def __init__(self):
        super().__init__()

class GameView(arcade.View):
    def __init__(self) -> None:
        super().__init__()

        self.level = 1
        self.MAX_LEVELS = 3

        self.level1 = arcade.load_tilemap(":assets:/levels/level 1.tmx", use_spatial_hash = True)
        self.level2 = arcade.load_tilemap(":assets:/levels/level 2.tmx", use_spatial_hash = True)
        self.level3 = arcade.load_tilemap(":assets:/levels/level 3.tmx", use_spatial_hash = True)

        self.levels = [self.level1, self.level2, self.level3]
        self.scenes = []
        self.enemy_lists = []
        #self.level1.sprite_lists["grnd"].rescale(2.0)

        mario_sheet = ":assets:/images/paper mario.png"
        mario_jump_frame = ":assets:/images/paper mario jump.png"
        self.mario_keys = {'left': arcade.key.A, 'right': arcade.key.D, 'down': arcade.key.S, 'up': arcade.key.W}
        self.mario_keystates = {arcade.key.A: False, arcade.key.D: False, arcade.key.S: False, arcade.key.W: False}
        self.mario_directions = {'left': False, 'right': False, 'down': False, 'up': False}
        self.mario = player.Player(
                                   ":assets:/images/paper mario jump.png", 
                                   ":assets:/images/paper mario.png",
                                   True,
                                   scale = 0.5, 
                                   grnd = self.level1.sprite_lists["grnd"], 
                                   x = 100, 
                                   y = self.center_y,
                                   keystate_map = self.mario_keystates,
                                   key_map = self.mario_keys)
        self.mario_SPEED = 500

        self.player_list = arcade.SpriteList()
        self.player_list.append(self.mario)

        self.camera = arcade.camera.Camera2D()
        self.camera_bg = arcade.camera.Camera2D()
        self.camera.zoom = 0.75

        self.last_checkpoint = "entrance"

        for i in range (len(self.levels)):
            scene = GameScene()

            enemy_list = arcade.SpriteList(use_spatial_hash=True)

            self.mario.position = self.levels[i].sprite_lists["entrance"][0].center_x, self.levels[i].sprite_lists["entrance"][0].center_y
            self.mario_x = self.center_x
            self.mario_y = self.center_y

            grnd_list = self.levels[i].sprite_lists["grnd"]
            barnacle_list = arcade.SpriteList()
            for barnacle_tile in self.levels[i].sprite_lists["barnacles"]:
                barnacle_obj = barnacle.Barnacle(1, barnacle_tile.center_x, barnacle_tile.center_y)
                barnacle_list.append(barnacle_obj)
                enemy_list.append(barnacle_obj)
            self.levels[i].sprite_lists["barnacles"].clear()

            bee_list = arcade.SpriteList()
            for bee_tile in self.levels[i].sprite_lists["bees"]:
                bee_obj = bee.Bee(1, bee_tile.center_x, bee_tile.center_y, 512)
                bee_list.append(bee_obj)
                enemy_list.append(bee_obj)
            self.levels[i].sprite_lists["bees"].clear()

            saw_list = arcade.SpriteList()
            for saw_tile in self.levels[i].sprite_lists["saws"]:
                saw_obj = saw.Saw(1, saw_tile.center_x, saw_tile.center_y, 512)
                saw_list.append(saw_obj)
                enemy_list.append(saw_obj)
            self.levels[i].sprite_lists["saws"].clear()

            scene.add_sprite_list("other", sprite_list=self.levels[i].sprite_lists["other"])
            scene.add_sprite("entrance", sprite=self.levels[i].sprite_lists["entrance"][0])
            scene.add_sprite("exit", sprite=self.levels[i].sprite_lists["exit"][0])
            scene.add_sprite_list("saws", sprite_list=saw_list)
            scene.add_sprite_list("barnacles", sprite_list=barnacle_list)
            scene.add_sprite_list("grnd", sprite_list=grnd_list)
            scene.add_sprite_list("bees", sprite_list=bee_list)

            self.enemy_lists.append(enemy_list)

            self.scenes.append(scene)
        
        self.scene = self.scenes[self.level - 1]
        self.mario.set_grnd(self.levels[self.level - 1].sprite_lists["grnd"])

        max_x = GRID_PIXEL_SIZE * self.level1.width * GRID_PIXEL_SIZE
        max_y = GRID_PIXEL_SIZE * self.level1.height * GRID_PIXEL_SIZE
        self.camera_bounds = arcade.LRBT(
            (self.window.width/2) /self.camera.zoom,
            max_x - (self.window.width/2)/self.camera.zoom, 
            (self.window.height/2) /self.camera.zoom,
            max_y - (self.window.height/2) /self.camera.zoom
        ) #end of the level without seeing the edge (while taking camera zoom into consideration)

        
        self.bg_music = arcade.load_sound(":assets:/sounds/fossilfalls.wav")
        self.bg_music2 = arcade.load_sound(":assets:/sounds/purple comet.mp3")
        self.bg_music_list = (self.bg_music, self.bg_music2)

        self.door_sound = arcade.load_sound(":assets:/sounds/pipe.wav")
        self.die_sound = arcade.load_sound(":assets:/sounds/die.wav")

        arcade.play_sound(self.bg_music_list[random.randint(0,1)], volume=1, loop = True)

        self.background = arcade.load_texture(":assets:/images/bg2.png")
        #self.background_color = (119, 150, 244)
    
    def next_level(self):
        if self.level < self.MAX_LEVELS:
            self.level += 1
            self.scene = self.scenes[self.level - 1]

            self.mario.set_grnd(self.levels[self.level - 1].sprite_lists["grnd"])

            self.mario.position = self.levels[self.level - 1].sprite_lists["entrance"][0].center_x, self.levels[self.level - 1].sprite_lists["entrance"][0].center_y
            self.mario_x = self.center_x
            self.mario_y = self.center_y
        self.last_checkpoint = "entrance"
    
    def prev_level(self):
        if self.level > 1:
            self.level -= 1
            self.scene = self.scenes[self.level - 1]
            self.mario.set_grnd(self.levels[self.level - 1].sprite_lists["grnd"])

            self.mario.position = self.levels[self.level - 1].sprite_lists["exit"][0].center_x, self.levels[self.level - 1].sprite_lists["exit"][0].center_y
            self.mario_x = self.center_x
            self.mario_y = self.center_y
        self.last_checkpoint = "exit"

    def hit(self):
        arcade.play_sound(self.die_sound)
        if self.last_checkpoint == "entrance":
            self.mario.position = self.levels[self.level - 1].sprite_lists["entrance"][0].center_x, self.levels[self.level - 1].sprite_lists["entrance"][0].center_y
        if self.last_checkpoint == "exit":
            self.mario.position = self.levels[self.level - 1].sprite_lists["exit"][0].center_x, self.levels[self.level - 1].sprite_lists["exit"][0].center_y
        


    def on_draw(self) -> None:
        self.clear()
        self.camera_bg.use()
        arcade.draw_texture_rect(self.background, arcade.XYWH(self.center_x, self.center_y, self.width, self.height))
        self.camera.use()
        self.scene.draw()
        self.player_list.draw()
        #self.mario.draw_hit_box(arcade.color.WHITE, 2)

    def on_update(self, delta_time: float):
        self.mario.movement(delta_time)
        self.mario.update_animation()
        self.scene.update(delta_time)
        if self.mario.collides_with_list(self.enemy_lists[self.level - 1]) or  self.mario.center_y < -128:
            self.hit()
        self.pan(CAMERA_PAN_SPEED)

    def on_key_press(self, symbol, modifiers):
        if symbol == self.mario.key_map['right']:
            self.mario.keystate_map[self.mario.key_map['right']] = True
        if symbol == self.mario.key_map['left'] :
            self.mario.keystate_map[self.mario.key_map['left']]  = True
        if symbol == self.mario.key_map['up'] :
            self.mario.keystate_map[self.mario.key_map['up']]  = True
        if symbol == self.mario.key_map['down'] :
            self.mario.keystate_map[self.mario.key_map['down']]  = True
            if abs(self.mario.center_x - self.levels[self.level - 1].sprite_lists["exit"][0].center_x) < 50 and abs(self.mario.center_y - self.levels[self.level - 1].sprite_lists["exit"][0].center_y) < 50 :
                self.next_level()
                arcade.play_sound(self.door_sound)
            elif abs(self.mario.center_x - self.levels[self.level - 1].sprite_lists["entrance"][0].center_x) < 50 and abs(self.mario.center_y - self.levels[self.level - 1].sprite_lists["entrance"][0].center_y) < 50 :
                self.prev_level()
                arcade.play_sound(self.door_sound)

    def on_key_release(self, symbol, modifiers):
        if symbol == self.mario.key_map['right']:
            self.mario.keystate_map[self.mario.key_map['right']] = False
        if symbol == self.mario.key_map['left'] :
            self.mario.keystate_map[self.mario.key_map['left']]  = False
        if symbol == self.mario.key_map['up'] :
            self.mario.keystate_map[self.mario.key_map['up']]  = False
        if symbol == self.mario.key_map['down'] :
            self.mario.keystate_map[self.mario.key_map['down']]  = False
    
    def pan(self, friction: float = 1.0):
        self.camera.position = arcade.math.smerp_2d(
            self.camera.position, 
            self.mario.position, 
            self.window.delta_time,
            friction)
        self.camera.position = arcade.camera.grips.constrain_xy(
            self.camera.view_data,
            self.camera_bounds
        )
        
game = GameView()
window.show_view(game)
arcade.run()