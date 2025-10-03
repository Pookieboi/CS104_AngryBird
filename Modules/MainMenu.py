import pygame as py
from constants import *
from Modules.Button import Button
from Modules.settings import Settings
from Modules.gamestates import gamestate

# Load menu images
MainMenuBg = py.image.load("media/BackgroundMainMenu.jpg")
MainMenuBg = py.transform.scale(MainMenuBg, (ScreenWidth, ScreenHeight))
MBgAirBlocks = py.transform.scale(py.image.load("media/AirBlocks.jpeg"), (150,113))  
MBgElevatedBlocks = py.transform.scale(py.image.load("media/Elevatedblocks.jpeg"), (180,135))
MBgSpace = py.transform.scale(py.image.load("media/BackgroundSpace.jpg"), (150,113))
PlayerText = py.image.load("media/PlayerTextbox.png").convert_alpha()
PlayerText = py.transform.scale(PlayerText, (250,150))
Settingsbuttonimage = py.transform.scale(py.image.load("media/SettingsButton.png"), (80,80))

def MainMenu():
    global Player1, Player2, P1copy, P2copy,MusicMainmenu
    
    RunMM = True
    MMtext = Font.render("Input Player Names", True, "White")
    MMtextrect = MMtext.get_rect(center=(ScreenWidth/2,40))
    Player1text = Font.render("Player 1", True, "Red")
    Player2text = Font.render("Player 2", True, "Red")
    
    # Create buttons
    AirBlocksbutton = Button(275, 260, MBgAirBlocks) 
    Spacebutton = Button(770, 260, MBgSpace)
    ElevatedBlocksbutton = Button(510, 240, MBgElevatedBlocks)
    
    # Create text input boxes
    P1box = Button(100, 80, PlayerText)
    P2box = Button(900, 80, PlayerText)
    Player1textrect = Player1text.get_rect(center=(3+P1box.rect.topleft[0]+(P1box.rect[2])/2,90))
    Player2textrect = Player2text.get_rect(center=(P2box.rect.topleft[0]+(P2box.rect[2])/2,90))
    
    SelectMaptext = Font.render("Select Map", True, "Red")
    SelectMaptextrect = SelectMaptext.get_rect(center=(ScreenWidth/2,200))
    
    Settingsbutton = Button(1100, 500, Settingsbuttonimage)
    Mapselectlocke = True
    locktext = Font.render("Enter both names to select map", True, "White")
    locktextrect = locktext.get_rect(center=(ScreenWidth/2, 450))
    open = False
    
    # Start music if enabled
    if gamestate.mainmenu:
        MainMenuChannel.play(MainMenutrack, loops=-1)
    Spacebutton.clicked=False
    ElevatedBlocksbutton.clicked=False
    AirBlocksbutton.clicked=False  
    
    while RunMM:
        py.display.set_caption('Main Menu')
        screen.blit(MainMenuBg, (0,0)) 
        
        # Draw UI elements
        P1box.draw()
        P2box.draw()
        AirBlocksbutton.draw()
        ElevatedBlocksbutton.draw()
        Spacebutton.draw()
        Settingsbutton.draw() 
        
        # Handle settings
        Settings(open)
        if Settingsbutton.clicked:
            Settingsbutton.clicked = False
            open = not open
          
        # Draw text elements
        screen.blit(MMtext, MMtextrect)
        screen.blit(Player1text, Player1textrect)
        screen.blit(Player2text, Player2textrect)
        screen.blit(SelectMaptext, SelectMaptextrect)
        
        # Render player name inputs
        P1text = InputTextfont.render(Player1, True, "Black")
        P1textrect = P1text.get_rect(center=P1box.rect.center)
        screen.blit(P1text, P1textrect)

        P2text = InputTextfont.render(Player2, True, "Black")
        P2textrect = P2text.get_rect(center=P2box.rect.center)
        screen.blit(P2text, P2textrect)

        # Check if both names are entered
        if   len(Player1) > 0 and len(Player2) > 0:
            Mapselectlocke = False
        else:
            Mapselectlocke=True
            screen.blit(locktext, locktextrect)
        
        
        for event in py.event.get():
            if event.type==py.QUIT:
                gamestate.changestate("quit")
                return
            
            if event.type==py.MOUSEBUTTONDOWN:
                if P1box.rect.collidepoint(event.pos):
                    P1box.clicked = True
                    P2box.clicked = False
                elif P2box.rect.collidepoint(event.pos):
                    P2box.clicked = True
                    P1box.clicked = False
                else:
                    P1box.clicked = False
                    P2box.clicked = False
            if event.type==py.KEYDOWN:

                if P1box.clicked  :
                   
                    if event.type==py.KEYDOWN:
                        if event.key==py.K_BACKSPACE:
                            Player1=Player1[:-1]
                        
                        else:
                            Player1+=event.unicode
                            
                    
                if P2box.clicked :
                  
                    if event.type==py.KEYDOWN:
                        if event.key==py.K_BACKSPACE:
                            Player2=Player2[:-1]
                        
                        else:
                            Player2+=event.unicode
                            
        # Map selection (only if not typing and both names entered)
        if Mapselectlocke:
            if ElevatedBlocksbutton.clicked:
                ElevatedBlocksbutton.clicked=False
        if not Mapselectlocke and not P1box.clicked and not P2box.clicked:
            if AirBlocksbutton.clicked:
    
                AirBlocksbutton.clicked = False
                RunMM = False
                gamestate.player1 = Player1
                gamestate.player2 = Player2
                Player1 = ""
                Player2 = ""
                gamestate.changestate("air")
                return 
            
            elif ElevatedBlocksbutton.clicked:
            
                ElevatedBlocksbutton.clicked = False
                RunMM = False
                gamestate.player1 = Player1
                gamestate.player2 = Player2
                Player1 = ""
                Player2 = ""
                gamestate.changestate("elevated")
                return
            
            elif Spacebutton.clicked:
              
                Spacebutton.clicked = False
                RunMM = False
                gamestate.player1 = Player1
                gamestate.player2 = Player2
                Player1 = ""
                Player2 = ""
                gamestate.changestate("space")
                return

        py.display.update()