import arcade

class Player(arcade.Sprite):
    def __init__(self, jump_frame: str, run_anim_sheet: str, flip: bool, scale: float, grnd: arcade.SpriteList, x: float, y: float, keystate_map: dict[int, bool], key_map: dict[str, int]) -> None:
        #It's also probably better to pass the entire scene instead of just the ground, as then you can retrieve all objects as interactables
        self.run_anim_sheet = arcade.load_spritesheet(run_anim_sheet)
        self.texture_list = self.run_anim_sheet.get_texture_grid((1024.0/6, 2498.0/11), 6, 62) #don't do this, I hardcoded the texture grid while I was making this and its a very bad habit. Pass the texture list instead like in the sprites and animated sprites demo
        self.run_anim = []
        for frame in self.texture_list:
            frame_to_add = frame
            if flip:
                frame_to_add = frame.transform(arcade.texture.transforms.FlipLeftRightTransform)
            self.run_anim.append(frame_to_add)
        self.run_frames = len(self.run_anim)

        self.idle_frame = self.run_anim[0]
        self.jump_frame = arcade.load_texture(jump_frame)

        self.running = False
        self.cur_frame = 0
        self.FRAME_SPEED = 2

        super().__init__(path_or_texture = self.idle_frame, scale = scale, center_x = x, center_y = y)
        
        custom_hitbox_pts = [((-self.width/4)/scale, (self.height/2)/scale),  
                        (-(self.width/2)/scale, 0), 
                        (-(self.width/2)/scale, -(self.height/4)/scale), 
                        (-(self.width/4)/scale, -(self.height/2 - 10)/scale), 
                        ((self.width/4)/scale, -(self.height/2 - 10)/scale), 
                        ((self.width/2)/scale, -(self.height/4)/scale),
                        ((self.width/2)/scale, 0),
                        ((self.width/4)/scale, (self.height/2)/scale)]
        self.custom_hitbox = arcade.hitbox.HitBox(custom_hitbox_pts, scale=self.scale) #so arcade sees that the hitbox is scaled the same as the sprite, so that when it flips it retains the scale
        self.hit_box = self.custom_hitbox

        self.set_grnd(grnd)

        self.keystate_map = keystate_map
        self.key_map = key_map
        
        self.ACCEL = 50
        self.FRICTION = 0.9
        self.TERMINAL_YV = 100
        self.GRAVITY = 50
        self.JUMP = 1000
        self.is_slope = False

        self.center_x = x
        self.center_y = y

        self.xv = 0
        self.yv = 0

        self.airborne = False
        self.dir = 1

        self.jump_sound = arcade.load_sound(":my_assets:/sounds/jump.wav")

    def set_grnd(self, grnd: arcade.SpriteList):
        self.grnd = grnd

    def movement(self, ts: float):
        self.move_x(ts)
        self.move_y(ts)
        
    def move_x(self, ts: float):
        self.xv *= self.FRICTION
        self.center_x += self.xv * ts
        while self.collides_with_list(self.grnd):
            self.center_y += abs(self.xv) * ts
            if self.collides_with_list(self.grnd):
                self.center_y -= abs(self.xv) * ts
                self.xv = 0
            self.center_x -= self.dir
        if self.keystate_map[self.key_map['right']]:
            if self.dir == -1:
                self.scale_x *= -1
                self.xv = 0
            self.xv += self.ACCEL
            self.dir = 1
        if self.keystate_map[self.key_map['left']]:
            if self.dir == 1:
                self.scale_x *= -1
                self.xv = 0
            self.xv -= self.ACCEL
            self.dir = -1

    def move_y(self, ts: float):
        self.center_y += self.yv * ts
        if self.collides_with_list(self.grnd):
            if self.yv <= 0:
                self.airborne = False
            self.center_y -= self.yv * ts
            self.yv = 0
        else:
            if self.yv < -self.GRAVITY * 6: self.airborne = True
            self.yv -= self.GRAVITY
        if not self.airborne and self.keystate_map[self.key_map['up']]:
            self.yv = self.JUMP
            self.airborne = True
            arcade.play_sound(self.jump_sound)
    
    def update_animation(self):
        if abs(self.xv) > 50:
            self.running = True
        else:
            self.running = False
        if self.airborne:
            self.texture = self.jump_frame
        elif self.running:
            self.texture = self.run_anim[self.cur_frame]
            if self.cur_frame < self.run_frames - self.FRAME_SPEED:
                self.cur_frame += self.FRAME_SPEED
            else:
                self.cur_frame = 0
        else:
            self.texture = self.idle_frame
            self.cur_frame = 0



        