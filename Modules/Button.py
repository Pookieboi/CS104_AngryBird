import pygame as py
from constants import *

class Button():
    def __init__(self,x,y,image):
        self.image=image
        self.rect=self.image.get_rect()
        self.rect.topleft=(x,y)
        self.clicked=False
        self.was_pressed = False    
    def draw(self):
        pos=py.mouse.get_pos()
        if self.rect.collidepoint(pos):
            #allowing single click not multiple presses
            if py.mouse.get_pressed()[0] == 1:
                if not self.was_pressed:
                    self.clicked = True
                self.was_pressed = True
            else:
                self.was_pressed = False
        else:
            self.was_pressed = False
        screen.blit(self.image,(self.rect.x,self.rect.y))
      