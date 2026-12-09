"""Non-operational elevator call controller."""
from ursina import invoke, color

class ElevatorCall:
    def __init__(self, lamp, narrate, chime):
        self.lamp=lamp
        self.narrate=narrate
        self.chime=chime
        self.pending=False
        self.generation=0

    def near(self, player):
        return player.z < 6.8 and (player.x-37)**2+(player.z-6.4)**2 < 2.4**2

    def call(self):
        if self.pending: return
        self.pending=True
        self.lamp.color=color.yellow
        self.narrate('The elevator has acknowledged your request.')
        invoke(self.arrive,self.generation,delay=2.5)

    def arrive(self,generation):
        if generation != self.generation: return
        self.pending=False
        self.lamp.color=color.rgb32(130,140,145)
        self.chime()
        self.narrate('Whether it intends to act upon it is another matter entirely.')

    def reset(self):
        self.generation+=1
        self.pending=False
        self.lamp.color=color.rgb32(130,140,145)
