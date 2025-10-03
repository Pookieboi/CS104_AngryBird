import pygame as py
from constants import *
from Modules.Button import Button
# Load images
Startbutton = py.image.load("media/StartButton.png").convert_alpha()
Startbutton = py.transform.scale(Startbutton, (400, 160))
bg = py.image.load("media/Loadingbg.jpg")
bg = py.transform.scale(bg, (ScreenWidth, ScreenHeight)) 
LoadingText = LoadingScreenFont.render("LOADING", True,"black")
LoadingTextrect = LoadingText.get_rect(center=((2*barx+barwidth)/2, bary-50))

def LoadingWindow():
    
    start_button = Button(400, 180, Startbutton)
    running = True
    Loadinbutton = True
    progress = 0
    showbutton = False
    
    while running:
        py.display.set_caption('Loading Window')
        screen.blit(bg, (0, 0))
        #Drawing Loading bar
        if Loadinbutton:
            py.draw.rect(screen, "black", (barx, bary, barwidth, barheight), 5)
            filled_width = (progress / 100) * barwidth
            py.draw.rect(screen, "grey", (barx+5, bary+5, filled_width, barheight-10))
            screen.blit(LoadingText, LoadingTextrect)
        
        if showbutton:
            start_button.draw()

        for event in py.event.get():
            if event.type == py.QUIT:
                running = False      
                return "quit"
        
        if progress < 98:
            progress += 1
            py.time.delay(10)  
        else:
            Loadinbutton = False
            showbutton = True
        
        if start_button.clicked:
            start_button.clicked = False
            running = False
            return "menu"     
        
        Clock.tick(60)
        py.display.update()