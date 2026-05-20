import arcade
from pathlib import Path

assets_path =  Path(__file__).parent.parent.resolve() / Path("assets")

arcade.resources.add_resource_handle("my_assets", assets_path)

class Saw(arcade.Sprite):
    def __init__(self, scale: float, x: float, y: float, range: float) -> None:
        self.neutral_frame = arcade.load_texture(":my_assets:/images/enemies/saw.png")

        self.x = x
        self.y = y

        self.range = range
        
        super().__init__(path_or_texture = self.neutral_frame, scale = scale, center_x = x, center_y = y)

        self.state = "up"

        self.SPEED = 8

        self.ROTATION_SPEED = 20

    def update(self, delta_time: float):
        self.angle += self.ROTATION_SPEED
        if self.state == "up":
            self.center_y += self.SPEED
            if self.center_y - self.y >= self.range:
                self.state = "down"
        if self.state == "down":
            self.center_y -= self.SPEED
            if self.center_y - self.y <= 0:
                self.state = "up"