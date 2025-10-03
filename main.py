import pygame as py
from Modules.LoadingScreen import LoadingWindow
from Modules.gamestates import gamestate
from Modules.MainMenu import MainMenu
from Modules.Winner import WinnerScreen
from Modules.Space import Space
from Modules.Moving import AirBlocks
from Modules.Elevated import ElevatedBlocks

def main():
    py.init()
    
    running = True
    #changing states using gamestates module
    while running:
        Currentstate = gamestate.currentstate
        if Currentstate=="quit":
            running=False
        if Currentstate == "loading":
            result = LoadingWindow()
            if result == "quit":
                running = False
            elif result == "menu":
                gamestate.changestate("menu")
                
        elif Currentstate == "menu":
            MainMenu()
            
        elif Currentstate == "space":
            Space()
            
        elif Currentstate == "air":
            AirBlocks()
            
        elif Currentstate == "elevated":
            ElevatedBlocks()
            
        elif Currentstate == "winner":
            result = WinnerScreen(gamestate.winner)
            if result == "quit":
                running = False
            elif result == "menu":
                gamestate.changestate("menu")
                
        
    
    py.quit()

if __name__ == "__main__":
    main()