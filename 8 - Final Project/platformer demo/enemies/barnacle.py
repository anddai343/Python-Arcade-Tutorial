import arcade
from pathlib import Path

assets_path =  Path(__file__).parent.parent.resolve() / Path("assets")

arcade.resources.add_resource_handle("my_assets", assets_path)

class Barnacle(arcade.Sprite):
    def __init__(self, scale: float, x: float, y: float) -> None:
        self.neutral_frame = arcade.load_texture(":my_assets:/images/enemies/barnacle.png")
        self.bite_frame = arcade.load_texture(":my_assets:/images/enemies/barnacle_attack.png")

        self.x = x
        self.y = y

        self.h = self.neutral_frame.height
        
        super().__init__(path_or_texture = self.neutral_frame, scale = scale, center_x = x, center_y = y - self.h)

        self.TIME = 32
        self.state = "rising"

        self.PAUSE_TIME = 3

        self.elapsed = 0

    def update(self, delta_time: float):
        if self.state == "rising":
            if self.center_y < self.y:
                self.center_y += self.h/self.TIME
            else:
                self.texture = self.bite_frame
                self.center_y = self.y
                self.state = "pause1"
        if self.state == "pause1":
            self.elapsed += delta_time
            if(self.elapsed >= self.PAUSE_TIME):
                self.texture = self.neutral_frame
                self.elapsed = 0
                self.state = "falling"
        if self.state == "falling":
            if self.center_y > self.y - self.h:
                self.center_y -= self.h/self.TIME
            else:
                self.center_y = self.y - self.h
                self.state = "pause2"
        if self.state == "pause2":
            self.elapsed += delta_time
            if(self.elapsed >= self.PAUSE_TIME):
                self.elapsed = 0
                self.state = "rising"