import arcade
from pathlib import Path

window = arcade.Window(title="hi")
window.center_window()

assets_path = Path(__file__).parent / Path("assets") #retrieves the global path of the parent directory (outside project dir) then joins it with assets to get the assets path
images_path = Path(assets_path) / Path("images") #just an extension to the images folder

arcade.resources.add_resource_handle("assets", assets_path) #these enables you to use resource handles when retrieving your asset files, allowing for faster and more readable access
arcade.resources.add_resource_handle("images", images_path)

class AnimatedSprite(arcade.Sprite):
    def __init__(self, x: float, y: float, texture_list: list[arcade.Texture]):
        super().__init__(texture_list[0], center_x = x, center_y = y)
        self.texture_list = texture_list
        self.frame = 0

        self.time_elapsed = 0
        self.FRAMERATE = 1/30

    def update(self, delta_time: float = 1/60, *args, **kwargs) -> None:
        #if you want to slow the animation down only run this condition if time_elapsed >= framerate, then reset time_elapsed. Add delta time to time elapsed on each update.
        if self.frame < len(self.texture_list):
            self.texture = self.texture_list[self.frame]
            self.frame += 1 #change to 2 for a faster animation (skips an intermediate frame)
        else:
            self.frame = 0
            self.texture = self.texture_list[self.frame]


class gameview(arcade.View):
    def __init__(self) -> None:
        super().__init__()
        luigi_img = r":assets:\images\luigi.png" #Using assets handle
        self.luigi_sprite = arcade.Sprite(luigi_img, scale = 0.05)
        self.luigi_sprite.position = self.center_x/2, self.center_y
        self.sprite_list = arcade.SpriteList()
        self.sprite_list.append(self.luigi_sprite)

        paper_mario_sheet = arcade.load_spritesheet(r":images:\paper mario.png") #Using images handle
        mario_texture_list = paper_mario_sheet.get_texture_grid((1024.0/6, 2498.0/11), columns=6, count=62)
        self.mario = AnimatedSprite(3*self.center_x/2, self.center_y, mario_texture_list)
        self.mario.scale = 0.3
        self.sprite_list.append(self.mario)

    def on_draw(self) -> None:
        self.clear()
        self.sprite_list.draw()

    def on_update(self, delta_time: float):
        self.sprite_list.update()

game = gameview()
window.show_view(game)
arcade.run()