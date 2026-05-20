import arcade
import random

SCREEN_WIDTH = 1280
SCREEN_HEIGHT = 720

class ecosystem():
    def __init__(self):
        pass

    id_to_list = {} #Python does not create a copy of the list themselves - it uses references to the list. So any modifications made to the list values will automatically update!

    producer_list = arcade.SpriteList(use_spatial_hash=True) #Spatial hash is an extremely useful tool for optimizing collisions and is near mandatory at large scales
    primary_list = arcade.SpriteList(use_spatial_hash=True)
    apex_list = arcade.SpriteList(use_spatial_hash=True)

    #Each type of organism in an ecosystem has an id used to track what species they prey on
    id_to_list[1] = producer_list
    id_to_list[2] = primary_list
    id_to_list[3] = apex_list

    class Organism(arcade.SpriteCircle):
        #The variables defined outside init are class variables - variables not tied to specific instances. Kind of like java's static variables
        #To access them, you can either do ClassName.variable or type(self).variable. If other classes will inherit from this class, I recommend the latter for robustness.
        spawn_time_range = (0,0)
        spawn_timer = 0
        spawn_time = 0

        lifespan = 0

        species_color = (255,255,255)
        id = 0
        size = 5

        #Works by adding species IDs into the prey list
        prey_list = []

        CARRYING_CAPACITY = 0

        def __init__(self, x: float, y: float) -> None:
            super().__init__(radius=type(self).size, color=type(self).species_color, center_x = x, center_y = y)
            #Time limits (in seconds) before an organism dies from hunger/natural causes
            self.hunger_timer = 0
            self.HUNGER_LIMIT = 0

            self.life_timer = 0

        @classmethod #The @classmethod decorator is necessary for defining class methods. Instead of passing self, you must pass cls (the class itself)
        def spawn(cls, delta_time: float, amount: int):
            cls.spawn_timer += delta_time
            if cls.spawn_timer >= cls.spawn_time:
                cls.spawn_timer = 0
                instance_list = []
                for i in range(amount):
                    spawned_instance = cls(x=random.uniform(0, SCREEN_WIDTH), y=random.uniform(0, SCREEN_HEIGHT))
                    instance_list.append(spawned_instance)
                a, b = cls.spawn_time_range
                cls.spawn_time = random.uniform(a, b)
                return instance_list
            

        def update(self, delta_time: float):
            self.hunger_timer += delta_time
            self.life_timer += delta_time

            if self.hunger_timer >= self.HUNGER_LIMIT and self.HUNGER_LIMIT > 0 or self.life_timer >= self.lifespan: #or takes precedence over and lol
                self.kill() #kill is a destructor that also removes the object from all lists it exists on
            
            for prey in type(self).prey_list:
                hit_list = arcade.check_for_collision_with_list(self, ecosystem.id_to_list[prey]) #returns a list of sprites that an object collides with.
                if hit_list:
                    self.hunger_timer = 0
                    for obj in hit_list:
                        obj.kill()

    class Producer(Organism):
        spawn_time_range = (0.2,0.3)
        spawn_timer = 0
        spawn_time = 0
        lifespan = 10

        species_color = (0,255,0,100)
        id = 1
        size = 5

        CARRYING_CAPACITY = 10000

        def __init__(self, x: float, y: float) -> None:
            super().__init__(x=x, y=y)
            self.HUNGER_LIMIT = -1
            ecosystem.producer_list.append(self)

    class Primary(Organism):
        spawn_time_range = (1,2)
        spawn_timer = 0
        spawn_time = 0
        lifespan = 50

        species_color = (0,0,255,100)
        id = 2
        size = 10

        prey_list = [1]
        
        CARRYING_CAPACITY = 1000

        def __init__(self, x: float, y: float) -> None:
            super().__init__(x=x, y=y)
            self.HUNGER_LIMIT = 5
            ecosystem.primary_list.append(self)
            

    class Apex(Organism):
        spawn_time_range = (3,5)
        spawn_timer = 0
        spawn_time = 0
        lifespan = 200

        species_color = (255,0,0,100)
        id = 3
        size = 25

        prey_list = [2]

        CARRYING_CAPACITY = 100

        def __init__(self, x: float, y: float) -> None:
            super().__init__(x=x, y=y)
            self.HUNGER_LIMIT = 10
            ecosystem.apex_list.append(self)

#Make your own species/mechanics!