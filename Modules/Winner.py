import pygame as py
from constants import *
from Modules.Button import Button
from Modules.gamestates import gamestate

# Load winner screen images
BgResult = py.image.load("media/BgResult.jpg")
BgResult = py.transform.scale(BgResult, (ScreenWidth, ScreenHeight))
exitbutton = py.image.load("media/Exitbutton.png")
exitbutton = py.transform.scale(exitbutton, (300,150))
menubutton = py.image.load("media/MenuButton.png")
menubutton = py.transform.scale(menubutton, (300,150))

def WinnerScreen(winner):
    
    #Initializing buttons and text
    RunR = True
    
    if winner == "left":
        text = f"{gamestate.player1} Wins!!"
    else:
        text = f"{gamestate.player2} Wins!!"
        
    Resulttext = Font.render(text, True, "White")
    Resulttextrect = Resulttext.get_rect(center=(ScreenWidth/2, ScreenHeight/2))
    
    Exitbutton = Button(200, 400, exitbutton)
    MenuButton = Button(700, 400, menubutton)
    
    while RunR:
        py.display.set_caption("Result")
        #Drawing ui elements
        screen.blit(BgResult, (0,0))
        screen.blit(Resulttext, Resulttextrect)
        
        Exitbutton.draw()
        MenuButton.draw()
        
        for event in py.event.get():
            if event.type == py.QUIT:
                RunR = False
                return "quit"
                
            if Exitbutton.clicked:
                Exitbutton.clicked = False
                RunR = False
                return "quit"
                
            if MenuButton.clicked:
                MenuButton.clicked = False
                RunR = False
                return "menu"
                
        py.display.update()
        Clock.tick(60)