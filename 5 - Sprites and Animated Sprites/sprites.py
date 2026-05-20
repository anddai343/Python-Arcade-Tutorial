import arcade
from pathlib import Path

window = arcade.Window(title="hi")
window.center_window()

class AnimatedSprite(arcade.Sprite):
    def __init__(self, x: float, y: float, texture_list: list[arcade.Texture]):
        super().__init__(texture_list[0], center_x = x, center_y = y)
        self.texture_list = texture_list
        self.frame = 0

        self.time_elapsed = 0
        self.FRAMERATE = 1/30

    def update(self, delta_time: float = 1/60, *args, **kwargs) -> None:
        if self.frame < len(self.texture_list):
            self.texture = self.texture_list[self.frame]
            self.frame += 1 #change to 2 for a faster animation (skips an intermediate frame)
        else:
            self.frame = 0
            self.texture = self.texture_list[self.frame]


class gameview(arcade.View):
    def __init__(self) -> None:
        super().__init__()
        luigi_img = "luigi.png" #For now, use absolute paths. I'll show you a more organized method later.
        self.luigi_sprite = arcade.Sprite(luigi_img, scale = 0.05)
        self.luigi_sprite.position = self.center_x/2, self.center_y
        self.sprite_list = arcade.SpriteList(use_spatial_hash=True)
        self.sprite_list.append(self.luigi_sprite)

        paper_mario_sheet = arcade.load_spritesheet("paper mario.png")
        mario_texture_list = paper_mario_sheet.get_texture_grid((1024.0/6, 2498.0/11), columns=6, count=62) #Chop up the spritesheet animations using its dimensions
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