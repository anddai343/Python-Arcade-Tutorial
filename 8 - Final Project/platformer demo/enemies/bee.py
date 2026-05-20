import arcade
from pathlib import Path

assets_path =  Path(__file__).parent.parent.resolve() / Path("assets")

arcade.resources.add_resource_handle("my_assets", assets_path)

class Bee(arcade.Sprite):
    def __init__(self, scale: float, x: float, y: float, range: float) -> None:
        self.neutral_frame = arcade.load_texture(":my_assets:/images/enemies/bee.png")
        self.move_frame = arcade.load_texture(":my_assets:/images/enemies/bee_move.png")

        self.x = x
        self.y = y

        self.range = range
        
        super().__init__(path_or_texture = self.neutral_frame, scale = scale, center_x = x, center_y = y)

        self.SPEED = 512/48
        self.state = "left"

        self.ANIM_TIME = 0.5

        self.elapsed = 0

    def update(self, delta_time: float):
        if self.state == "left":
            self.scale_x = 1
            self.center_x -= self.SPEED
            if self.x - self.center_x >= self.range:
                self.state = "right"
        if self.state == "right":
            self.scale_x = -1
            self.center_x += self.SPEED
            if self.x - self.center_x <= 0:
                self.state = "left"
        self.elapsed += delta_time
        if self.elapsed >= self.ANIM_TIME:
            self.elapsed = 0
            if self.texture == self.neutral_frame: 
                self.texture = self.move_frame
            else:
                self.texture = self.neutral_frame