import pygame as py
import math
from constants import *
from Modules.Button import Button
from Modules.Blocks import Blocks
from Modules.Birds import Birds
from Modules.utilities import *
from Modules.settings import Backiebackie
from Modules.MainMenu import MainMenu
from Modules.gamestates import gamestate
def Space():
    #initializing local variables
    RunC = True
    Bottom = 520
    xstarting = 30
    Allblock = DrawingBlocksspace(xstarting, Bottom, size)
    slingleftx1, slinglefty1 = 242, 417
    slingleftx2, slinglefty2 = 288, 420
    slingrightx1, slingrighty1 = 911, 386
    slingrightx2, slingrighty2 = 946, 387
    ScoreP1 = 0
    ScoreP2 = 0
    
    ispulling = False
    islaunced = False
    Birdtouse = None
    birddead = False
    leftactive = False
    rightactive = False
    firstplayer = Initialplayer()
    velo = None
    time = 0
    gravity = 10
    rebound = 0
    chance=0
    #Choosing staring player
    if firstplayer == "left":
        leftactive = True
    else:
        rightactive = True
    birdselected=None
        
    if gamestate.space:
        MainMenuChannel.stop()
        SpaceChannel.play(Spacebgtrack, loops=-1)
       
    BackButton = Button(10, 10, Backbuttonimage)
    
    while RunC:
        py.display.set_caption("Space")
        screen.blit(BgSpace, (0, 0))
        drawSling(xstarting, Bottom, "space")
        
        for block in Allblock:
            block.draw()
        
        xmouse, ymouse = py.mouse.get_pos()
        Player1scoretext = Font.render("P1:"+str(ScoreP1), True, "White")
        Player1scoretextrect = Player1scoretext.get_rect(center=(150,100))
        Player2scoretext = Font.render("P2:"+str(ScoreP2), True, "White")
        Player2scoretextrect = Player2scoretext.get_rect(center=(1000,100))
        screen.blit(Player1scoretext, Player1scoretextrect)
        screen.blit(Player2scoretext, Player2scoretextrect)
        #Bird selection logic
        if not birddead and Birdtouse is None:
            if chance %2==0:
                birdselected = Birdselection()
                
            if leftactive:
                Birdtouse = Birds((slingleftx1+slingleftx2)//2-10, (slinglefty1+slinglefty2)//2, birdselected, "left")
            else:
                Birdtouse = Birds((slingrightx1+slingrightx2)//2, (slingrighty1+slingrighty2)//2, birdselected, "right")
        #event handling
        for event in py.event.get():
            if event.type == py.QUIT:
                gamestate.changestate("quit")
                return
            if event.type == py.MOUSEBUTTONDOWN and not islaunced and Birdtouse:
                if Birdtouse.rect.collidepoint(xmouse, ymouse):
                    ispulling = True
            if event.type == py.MOUSEBUTTONUP and not islaunced and Birdtouse and ispulling:
                ispulling = False
                islaunced = True
                xmouse, ymouse = py.mouse.get_pos()
                startx = Birdtouse.rect.centerx
                starty = Birdtouse.rect.centery
                midpoint_x = (slingleftx1 + slingleftx2) // 2 if leftactive else (slingrightx1 + slingrightx2) // 2
                midpoint_y = (slinglefty1 + slinglefty2) // 2 if leftactive else (slingrighty1 + slingrighty2) // 2
                velo = velocalculation(Birdtouse.rect.centerx, Birdtouse.rect.centery, midpoint_x, midpoint_y)
                velo[0] *= 0.8
                velo[1] *= 0.8
            if ispulling:
                # Move bird with mouse while pulling
                if leftactive:
                    midpoint_x = (slingleftx1 + slingleftx2) // 2
                    midpoint_y = (slinglefty1 + slinglefty2) // 2
                else:
                    midpoint_x = (slingrightx1 + slingrightx2) // 2
                    midpoint_y = (slingrighty1 + slingrighty2) // 2
                dx = xmouse - midpoint_x
                dy = ymouse - midpoint_y
                dist = math.sqrt(dx*dx + dy*dy)
                max_dist = 80  # Maximum pull distance
                if dist > max_dist:
                    dx = dx * max_dist / dist
                    dy = dy * max_dist / dist
                Birdtouse.rect.centerx = midpoint_x + dx
                Birdtouse.rect.centery = midpoint_y + dy
        #drawing the lines and dots while pulling        
        if ispulling and Birdtouse: 
            if leftactive:
                midpoint_x = (slingleftx1 + slingleftx2) // 2
                midpoint_y = (slinglefty1 + slinglefty2) // 2
                Velo=velocalculation(Birdtouse.rect.centerx,Birdtouse.rect.centery,midpoint_x,midpoint_y)
                SLingdots(Birdtouse.rect.centerx,Birdtouse.rect.centery,Velo,gravity,0.8,"space")

                py.draw.line(screen, "black", (slingleftx1, slinglefty1), 
                            (Birdtouse.rect.centerx, Birdtouse.rect.centery), 5)
                py.draw.line(screen, "black", (slingleftx2, slinglefty2), 
                            (Birdtouse.rect.centerx, Birdtouse.rect.centery), 5)
            else:
                midpoint_x = (slingrightx1 + slingrightx2) // 2
                midpoint_y = (slingrighty1 + slingrighty2) // 2
                Velo=velocalculation(Birdtouse.rect.centerx,Birdtouse.rect.centery,midpoint_x,midpoint_y)
                SLingdots(Birdtouse.rect.centerx,Birdtouse.rect.centery,Velo,gravity,0.8,"space")

                py.draw.line(screen, "black", (slingrightx1, slingrighty1), 
                            (Birdtouse.rect.centerx, Birdtouse.rect.centery), 5)
                py.draw.line(screen, "black", (slingrightx2+10, slingrighty2), 
                            (Birdtouse.rect.centerx, Birdtouse.rect.centery), 5)
        
        if rebound > 0 and abs(velo[0]) < 0.5 and abs(velo[1]) < 0.5:
            birddead = True
        #Projectile motion and rebound and bird dead conditions
        if islaunced and velo is not None and  Birdtouse and not ispulling:
            time+=0.010
            distx=velo[0]*time
            disty=velo[1]*time+(0.5*10*(time**2))
            newx=round(distx+startx)
            newy=round(starty+disty)
            Birdtouse.rect.centerx=newx
            Birdtouse.rect.centery=newy

            if (Birdtouse.rect.right < 0 or Birdtouse.rect.left > ScreenWidth):
                birddead = True
            
            if Birdtouse.rect.bottom>Bottom and Birdtouse.rect.centerx>=865:
                rebound+=1
                Birdtouse.rect.bottom=Bottom
                velo[1]*=-0.9
                velo[0]*=0.8
                time=0
                startx=Birdtouse.rect.centerx
                starty=Bottom - Birdtouse.rect.height // 2
            elif Birdtouse.rect.bottom>Bottom+20 and Birdtouse.rect.centerx<=505:
                rebound+=1
                Birdtouse.rect.bottom=Bottom+20
                velo[1]*=-0.9
                velo[0]*=0.8
                time=0
                startx=Birdtouse.rect.centerx
                starty=Bottom+20 - Birdtouse.rect.height // 2
            elif Birdtouse.rect.bottom>Bottom+20 and (Birdtouse.rect.centerx>505 and Birdtouse.rect.centerx<865):
                birddead=True
            Sametype=False
            Opptype=False
            # Check block collisions
            for block in Allblock[:]:
                if Birdtouse.rect.colliderect(block.rect):
                    if Birdtouse.facing==block.side:
                        continue
                    if block.type=="stone" and Birdtouse.type=="black":
                        Sametype=True
                        block.health-=80
                    elif block.type=="ice" and Birdtouse.type=="blue":
                        Sametype=True
                        block.health-=80
                    elif block.type=="wood" and Birdtouse.type=="chuck":
                        Sametype=True
                        block.health-=80
                    else:
                        Opptype=True
                        block.health -= 40
                    block.imagechange()
                    if leftactive and Sametype:
                        ScoreP1+=100
                    elif leftactive and Opptype:
                        ScoreP1+=40
                    elif rightactive and Sametype:
                        ScoreP2+=100
                    else:
                        ScoreP2+=40
                    if block.health <= 0:
                        Allblock.remove(block)
                        #Game winner deciding logic
                        L=0
                        R=0      
                        for Bloks in Allblock:
                            if Bloks.rect.centerx<ScreenWidth//2:
                                L+=1
                            else:
                                R+=1
                        if L==0 and R!=0:
                            gamestate.winner = "right"
                            gamestate.changestate("winner")
                            RunC=False
                            
                        if L!=0 and R==0:
                            gamestate.winner = "left"
                            gamestate.changestate("winner")
                            RunC=False
                    
                    birddead = True
                    break  # Only one collision per bird
        #Backbutton mechanism     
        if not BackButton.clicked:
            BackButton.draw()
        if BackButton.clicked:
            BackButton.clicked=False
            thing=Backiebackie("space",Allblock)
            if thing=="mainmenu":
                SpaceChannel.stop()
                MainMenu()
                return
            elif thing=="replay":
                Space()
                return
            elif thing=="play":
                continue
            
        # Draw bird if exists
        if Birdtouse:
            Birdtouse.draw()
        
        # Switch players if bird is dead
        if birddead:
            rebound=0
            time=0
            Birdtouse = None
            islaunced = False
            birddead = False
            ispulling=False
            chance=chance+1
            leftactive, rightactive = rightactive, leftactive 
    
        py.display.update()
        