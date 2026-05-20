import arcade
import random
import ecosystem
import numpy as np

window = arcade.Window(title="hi")
window.center_window()

def logistic(k, y, cc):
    return int(k*y*(cc - y)) #dy/dx = ky(cc-y)

class gameview(arcade.View):
    def __init__(self) -> None:
        super().__init__()
        self.organism_list = arcade.SpriteList()

        for i in range(1000):
            to_add = ecosystem.ecosystem.Producer(x=random.uniform(0, self.width), y=random.uniform(0, self.height))
            self.organism_list.append(to_add)
        for i in range(250):
            to_add = ecosystem.ecosystem.Primary(x=random.uniform(0, self.width), y=random.uniform(0, self.height))
            self.organism_list.append(to_add)
        for i in range(25):
            to_add = ecosystem.ecosystem.Apex(x=random.uniform(0, self.width), y=random.uniform(0, self.height))
            self.organism_list.append(to_add)

        self.text_toggle = False

    def on_draw(self) -> None:
        self.clear()
        self.organism_list.draw()
        if self.text_toggle: #for debugging only, will slow the project down
            arcade.draw_text(f"producers: {int(len(ecosystem.ecosystem.producer_list))}", 10, 700, arcade.color.WHITE, 20)
            arcade.draw_text(f"primary: {int(len(ecosystem.ecosystem.primary_list))}", 10, 650, arcade.color.WHITE, 20)
            arcade.draw_text(f"apex: {int(len(ecosystem.ecosystem.apex_list))}", 10, 600, arcade.color.WHITE, 20)
            arcade.draw_text(f"total: {int(len(self.organism_list))}", 10, 550, arcade.color.WHITE, 20)

    def on_update(self, delta_time: float):
        if len(ecosystem.ecosystem.producer_list) > 0:
            #The logistic function causes the organism to grow at a speed proportional to its population before tapering off near its carrying capacity
            organism_instance_list = ecosystem.ecosystem.Producer.spawn(delta_time, logistic(0.25 / ecosystem.ecosystem.Producer.CARRYING_CAPACITY, int(len(ecosystem.ecosystem.producer_list) * random.uniform(0.85, 1)), ecosystem.ecosystem.Producer.CARRYING_CAPACITY))
            if organism_instance_list is not None: 
                for org in organism_instance_list:
                    self.organism_list.append(org)

        if len(ecosystem.ecosystem.primary_list) > 1:
            organism_instance_list = ecosystem.ecosystem.Primary.spawn(delta_time, logistic(0.25 / ecosystem.ecosystem.Primary.CARRYING_CAPACITY, int(len(ecosystem.ecosystem.primary_list) * random.uniform(0.85, 1)), ecosystem.ecosystem.Primary.CARRYING_CAPACITY))
            if organism_instance_list is not None: 
                for org in organism_instance_list:
                    self.organism_list.append(org)

        if len(ecosystem.ecosystem.apex_list) > 1:
            organism_instance_list = ecosystem.ecosystem.Apex.spawn(delta_time, logistic(0.25 / ecosystem.ecosystem.Apex.CARRYING_CAPACITY, int(len(ecosystem.ecosystem.apex_list) * random.uniform(0.85, 1)), ecosystem.ecosystem.Apex.CARRYING_CAPACITY))
            if organism_instance_list is not None: 
                for org in organism_instance_list:
                    self.organism_list.append(org)

        #SpriteLists have an update function, which calls update on every single sprite in the list.
        ecosystem.ecosystem.producer_list.update()
        ecosystem.ecosystem.primary_list.update()
        ecosystem.ecosystem.apex_list.update()

    def on_key_press(self, symbol, modifiers):
        if symbol == arcade.key.UP:
            self.text_toggle = not self.text_toggle

game = gameview()
window.show_view(game)
arcade.run()