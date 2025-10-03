import pygame as py
from constants import *
from Modules.Button import Button
from Modules.utilities import *
from Modules.gamestates import gamestate

# Load settings images
Musiconimage = py.transform.scale(py.image.load("media/MusicOnimage.png"), (80,80))
Musicoffimage = py.transform.scale(py.image.load("media/MusicOffimage.png"), (80,80))
MusicOnbutton = Button(1095, 410, Musiconimage)
MusicOffbutton = Button(1095, 410, Musicoffimage)

#Settings Button logic (main Menu)
def Settings(open):

    if open:
        if gamestate.mainmenu:
            MusicOnbutton.draw()
        else:
            MusicOffbutton.draw()
    #switching music off
    if MusicOnbutton.clicked:
        MusicOnbutton.clicked = False
        MainMenuChannel.pause()
       
        gamestate.changemusic("mainmenu",False)
        gamestate.changemusic("elevated",False)
        gamestate.changemusic("space",False)
        gamestate.changemusic("air",False)
       
    #switching musicon
    if MusicOffbutton.clicked:
        if MainMenuChannel.get_busy():
            MainMenuChannel.unpause() 
        else:
            MainMenuChannel.play(MainMenutrack, loops=-1)
        MusicOffbutton.clicked = False
        gamestate.changemusic("mainmenu",True)
        gamestate.changemusic("elevated",True)
        gamestate.changemusic("space",True)
        gamestate.changemusic("air",True)
       

#Back button on each map 
def Backiebackie(map, Allblocks):
    from Modules.Button import Button
    #initialization
    MusicOnimage=py.transform.scale(Musiconimage,(100,100))
    MusicOffimage=py.transform.scale(Musicoffimage,(100,100))

    ReplayButton = Button(400, 200, Replaybuttonimage)
    PlayButton = Button(520, 315, Playbuttonimage)
    MainMenubutton = Button(550, 200, MainMenuButonimage)
    MusicOnButton = Button(700, 200, MusicOnimage)
    MusicOffButton = Button(700, 200, MusicOffimage)
    Optionstext = Font.render("Options", True, "white")
    Optionstextrect = Optionstext.get_rect(center=(600,110))
    RunB = True
    
    while RunB:
        for event in py.event.get():
            if event.type == py.QUIT:
                RunB = False
        #Drawing the current situation i.e the maps,sling,blocks currently . 
        if map == "space":
            screen.blit(BgSpace, (0, 0))
            for blocks in Allblocks:
                blocks.draw()
            drawSling(30, 520, "space")
        elif map == "air":
            screen.blit(BgAirBlocks, (0, 0))
            for blocks in Allblocks:
                blocks.draw()
            drawSling(0, 0, "air")
        elif map == "elevated":
            screen.blit(BgElevatedBlocks, (0, 0))
            for blocks in Allblocks:
                blocks.draw()
            drawSling(0, 0, "elevated")
        #Drawing the transparent screen
        overlay = py.Surface((ScreenWidth, ScreenHeight))
        overlay.set_alpha(128)
        overlay.fill((0, 0, 0))
        screen.blit(overlay, (0, 0))
        screen.blit(Settingsmenuimage, (200, 50))
        #drawing ui elements
        ReplayButton.draw()
        PlayButton.draw()
        MainMenubutton.draw()
        screen.blit(Optionstext, Optionstextrect)
        
        if gamestate.mainmenu:
            MusicOnButton.draw()
        else:
            MusicOffButton.draw()
        #Music on button logic
        if MusicOnButton.clicked:
            MusicOnButton.clicked = False
            if map == "space":
                gamestate.changemusic("space",False)
                SpaceChannel.pause()
            elif map == "elevated":
                gamestate.changemusic("elevated",False)
                ElevatedChannel.pause()
            elif map == "air":
                gamestate.changemusic("air",False)
                AirChannel.pause()
            gamestate.changemusic("mainmenu",False)
        #Music off button logic
        if MusicOffButton.clicked:
            MusicOffButton.clicked = False
            if map == "space":
                gamestate.changemusic("space",True)
                if SpaceChannel.get_busy():
                    SpaceChannel.unpause()
                else:
                    SpaceChannel.play(Spacebgtrack, loops=-1)
            elif map == "elevated":
                gamestate.changemusic("elevated",True)
                if ElevatedChannel.get_busy():
                    ElevatedChannel.unpause()
                else:
                    ElevatedChannel.play(Elevatedbgtrack, loops=-1)
            elif map == "air":
                gamestate.changemusic("air",True)
                if AirChannel.get_busy():
                    AirChannel.unpause()
                else:
                    AirChannel.play(Airbgtrack, loops=-1)
            gamestate.changemusic("mainmenu",True)
        #Main menu button 
        if MainMenubutton.clicked:
            MainMenubutton.clicked = False
            RunB = False
            return "mainmenu"
        #Replay button         
        if ReplayButton.clicked:
            RunB = False
            ReplayButton.clicked = False
            if map == "space":
                SpaceChannel.stop()
            elif map == "elevated":
                ElevatedChannel.stop()
            elif map == "air":
                AirChannel.stop()
            return "replay"
        #Play button    
        if PlayButton.clicked:
            RunB = False
            PlayButton.clicked = False
            return "play"

        py.display.update()
 