import pygame as py
from constants import *

class GameState:
    def __init__(self):
        self.currentstate = "loading"
        self.mainmenu=True
        self.space=True
        self.air=True
        self.elevated=True
        self.winner = None
        self.player1 = ""
        self.player2 = ""
    #changing maps
    def changestate(self, newstate):
        self.currentstate = newstate
    #switching on and off music
    def changemusic(self,music,state):
        if music=="mainmenu":
            self.mainmenu=state
        elif music=="space":
            self.space=state
        elif music=="elevated":
            self.elevated==state
        elif music=="air":
            self.air=state

gamestate=GameState()