import pygame as py
from constants import *

# Load block images
StoneBlock = [
    py.transform.scale(py.image.load("media/Stone1.png").convert_alpha(), (size, size)),
    py.transform.scale(py.image.load("media/Stone2.png").convert_alpha(), (size, size)),
    py.transform.scale(py.image.load("media/Stone3.png").convert_alpha(), (size, size))
]

IceBlock = [
    py.transform.scale(py.image.load("media/Ice1.png").convert_alpha(), (size, size)),
    py.transform.scale(py.image.load("media/Ice2.png").convert_alpha(), (size, size)),
    py.transform.scale(py.image.load("media/Ice3.png").convert_alpha(), (size, size))
]

WoodBlock = [
    py.transform.scale(py.image.load("media/Wood1.png").convert_alpha(), (size, size)),
    py.transform.scale(py.image.load("media/Wood2.png").convert_alpha(), (size, size)),
    py.transform.scale(py.image.load("media/Wood3.png").convert_alpha(), (size, size))
]

class Blocks:
    def __init__(self, x, y, block_type, side, Size):
        self.type = block_type 
        self.Size = Size
        self.side = side
        self.health = 120
        self.image = None
        self.imagechange()
        self.rect = self.image.get_rect()
        self.rect.topleft = (x, y)
        self.hitbox = (x, y, size, size)
    #CHanging image according to health
    def imagechange(self):
        if self.type == "stone":
            if self.health == 120:
                self.image = StoneBlock[0]
            elif self.health == 80:
                self.image = StoneBlock[1]
            else:
                self.image = StoneBlock[2]
        elif self.type == "ice":
            if self.health == 120:
                self.image = IceBlock[0]
            elif self.health == 80:
                self.image = IceBlock[1]
            else:
                self.image = IceBlock[2]
        else:
            if self.health == 120:
                self.image = WoodBlock[0]
            elif self.health == 80:
                self.image = WoodBlock[1]
            else:
                self.image = WoodBlock[2]     
        if self.Size != 64:
            self.image = py.transform.scale(self.image, (self.Size, self.Size))
    
    def draw(self):
        screen.blit(self.image, self.rect)
