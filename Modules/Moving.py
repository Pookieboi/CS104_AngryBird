import pygame as py
import random
from constants import *
from Modules.Button import Button
from Modules.Blocks import Blocks
from Modules.Birds import Birds
from Modules.utilities import *
from Modules.settings import Backiebackie
from Modules.MainMenu import MainMenu
from Modules.gamestates import gamestate

def AirBlocks():
    #initialization
    
    RunA = True
    Bottom = 500
    Allblock = DrawingBlocksAir()
    gravity = 150
    slingleftx1, slinglefty1 = 132, 389
    slingleftx2, slinglefty2 = 161, 390
    slingrightx1, slingrighty1 = 1042, 395
    slingrightx2, slingrighty2 = 1063, 395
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
    chance=0
    if firstplayer == "left":
        leftactive = True
    else:
        rightactive = True
    birdselected=None   
    dir = [1, -1]
    Initialdirection = [random.choice(dir) for _ in range(8)]
    
    BackButton = Button(10, 10, Backbuttonimage)
    BackButton.clicked = False
    
    if gamestate.air:
        MainMenuChannel.stop()
        AirChannel.play(Airbgtrack, loops=-1)
        
    while RunA:
        py.display.set_caption("MovingBlocks")
        screen.blit(BgAirBlocks, (0, 0))
        drawSling(0, 0, "Air")
        
        for blocks in Allblock:
            blocks.draw()
        
        Player1scoretext=Font.render("P1:"+str(ScoreP1),True,"Red")
        Player1scoretextrect=Player1scoretext.get_rect(center=(330,60))
        Player2scoretext=Font.render("P2:"+str(ScoreP2),True,"Red")
        Player2scoretextrect=Player2scoretext.get_rect(center=(830,60))
        screen.blit(Player1scoretext,Player1scoretextrect)
        screen.blit(Player2scoretext,Player2scoretextrect)
        #Bird selection
        if not birddead and Birdtouse is None:
            if chance%2==0:
                birdselected = Birdselection()
            if leftactive:
                Birdtouse = Birds((slingleftx1+slingleftx2)//2-10, (slinglefty1+slinglefty2)//2, birdselected,"left")
            else:
                Birdtouse = Birds((slingrightx1+slingrightx2)//2, (slingrighty1+slingrighty2)//2, birdselected,"right")
        
        xmouse, ymouse = py.mouse.get_pos()
        for event in py.event.get():
            if event.type == py.QUIT:
                gamestate.changestate("quit")
                return
            if event.type == py.MOUSEBUTTONDOWN and not islaunced and Birdtouse:
                if Birdtouse.rect.collidepoint(xmouse, ymouse):
                    ispulling = True
            if event.type == py.MOUSEBUTTONUP and not islaunced and Birdtouse and ispulling:
                print("Mouse released! Launching bird.")
                ispulling=False
                islaunced = True
               
                startx=Birdtouse.rect.centerx
                starty=Birdtouse.rect.centery
                midpoint_x = (slingleftx1 + slingleftx2) // 2 if leftactive else (slingrightx1 + slingrightx2) // 2
                midpoint_y = (slinglefty1 + slinglefty2) // 2 if leftactive else (slingrighty1 + slingrighty2) // 2
                velo =velocalculation(Birdtouse.rect.centerx,Birdtouse.rect.centery,midpoint_x,midpoint_y)
                velo[0]*=4
                velo[1]*=4            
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
                max_dist = 80 
                if dist > max_dist:
                    dx = dx * max_dist / dist
                    dy = dy * max_dist / dist
                Birdtouse.rect.centerx = midpoint_x + dx
                Birdtouse.rect.centery = midpoint_y + dy
        #Pulling mechanism         
        if ispulling and Birdtouse: 
            if leftactive:
                midpoint_x = (slingleftx1 + slingleftx2) // 2
                midpoint_y = (slinglefty1 + slinglefty2) // 2
                Velo=velocalculation(Birdtouse.rect.centerx,Birdtouse.rect.centery,midpoint_x,midpoint_y)
                SLingdots(Birdtouse.rect.centerx,Birdtouse.rect.centery,Velo,gravity,4,"air")
                py.draw.line(screen, "black", (slingleftx1, slinglefty1), 
                            (Birdtouse.rect.centerx, Birdtouse.rect.centery), 5)
                py.draw.line(screen, "black", (slingleftx2, slinglefty2), 
                            (Birdtouse.rect.centerx, Birdtouse.rect.centery), 5)
            else:
                midpoint_x = (slingrightx1 + slingrightx2) // 2
                midpoint_y = (slingrighty1 + slingrighty2) // 2
                Velo=velocalculation(Birdtouse.rect.centerx,Birdtouse.rect.centery,midpoint_x,midpoint_y)
                SLingdots(Birdtouse.rect.centerx,Birdtouse.rect.centery,Velo,gravity,4,"air")

                py.draw.line(screen, "black", (slingrightx1, slingrighty1), 
                            (Birdtouse.rect.centerx, Birdtouse.rect.centery), 5)
                py.draw.line(screen, "black", (slingrightx2+10, slingrighty2), 
                            (Birdtouse.rect.centerx, Birdtouse.rect.centery), 5)

        
        #Moving the blocks    
        for i in range(len(Allblock)):
            Allblock[i].rect.y+=Initialdirection[i]
            if Allblock[i].rect.y<40:
                Initialdirection[i]=1
                Allblock[i].rect.top = 40
            elif Allblock[i].rect.bottom>350:
                Initialdirection[i]=-1
                Allblock[i].rect.bottom=350
                
            
        #projectile motion
        if islaunced and velo is not None and  Birdtouse and not ispulling:
            time+=0.030
            distx=velo[0]*time
            disty=velo[1]*time+(0.5*150*(time**2))
            newx=round(distx+startx)
            newy=round(starty+disty)
            Birdtouse.rect.centerx=newx
            Birdtouse.rect.centery=newy
            #bird dead conditions
            if (Birdtouse.rect.right < 0 or Birdtouse.rect.left > ScreenWidth or Birdtouse.rect.bottom>Bottom):
                birddead = True
            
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
                        index=Allblock.index(block)
                        Allblock.remove(block)
                        Initialdirection.pop(index)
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
                            RunA=False
                            return
                        
                        if L!=0 and R==0:
                            gamestate.winner = "left"
                            gamestate.changestate("winner")
                            RunA=False
                            
                    birddead = True
                    break  # Only one collision per bird
        #Back button and its logic   
        if not BackButton.clicked:
            BackButton.draw()
        if BackButton.clicked:
            BackButton.clicked=False
            thing=Backiebackie("air",Allblock)
            if thing=="mainmenu":
                AirChannel.stop()
                MainMenu()
                return
            elif thing=="replay":
                AirBlocks()
                return
            elif thing=="play":
                continue
            
        # Draw bird if exists
        if Birdtouse:
            Birdtouse.draw()
        
        # Switch players if bird is dead
        if birddead:
            time=0
            Birdtouse = None
            islaunced = False
            birddead = False
            ispulling=False
            chance=chance+1
            leftactive, rightactive = rightactive, leftactive 
        py.display.update()
        Clock.tick(60)