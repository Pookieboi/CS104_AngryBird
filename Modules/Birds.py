import pygame as py
from constants import *

# Load bird images

Redbird = py.image.load("media/Red.png")
Redbird = py.transform.scale(Redbird, (32, 32))
Bluebird = py.image.load("media/Blue.png")
Bluebird = py.transform.scale(Bluebird, (32, 32))
Blackbird = py.image.load("media/Black.png")
Blackbird = py.transform.scale(Blackbird, (32, 32))
Chuckbird = py.image.load("media/Chuck.png")
Chuckbird = py.transform.scale(Chuckbird, (32, 32))

class Birds:
    def __init__(self, x, y, birdtype, facing):
        self.type = birdtype
        self.facing = facing
        if facing == "left":
            if birdtype == "red":
                self.image = Redbird
            if birdtype == "black":
                self.image = Blackbird
            if birdtype == "blue":
                self.image = Bluebird
            if birdtype == "chuck":
                self.image = Chuckbird
        if facing == "right":
            if birdtype == "red":
                Redbirdright = Redbird.copy()
                Redbirdright = py.transform.flip(Redbirdright, True, False)
                self.image = Redbirdright
            if birdtype == "black":
                Blackbirdright = Blackbird.copy()
                Blackbirdright = py.transform.flip(Blackbirdright, True, False)
                self.image = Blackbirdright
            if birdtype == "blue":
                Bluebirdright = Bluebird.copy()
                Bluebirdright = py.transform.flip(Bluebirdright, True, False)
                self.image = Bluebirdright
            if birdtype == "chuck":
                Chuckbirdright = Chuckbird.copy()
                Chuckbirdright = py.transform.flip(Chuckbirdright, True, False)
                self.image = Chuckbirdright
        self.rect = self.image.get_rect()
        self.rect.topleft = (x, y)
          
    def draw(self):
        screen.blit(self.image, self.rect)