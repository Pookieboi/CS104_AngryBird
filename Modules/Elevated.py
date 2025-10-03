import pygame as py
from constants import *
from Modules.Button import Button
from Modules.Blocks import Blocks
from Modules.Birds import Birds
from Modules.utilities import *
from Modules.settings import Backiebackie
from Modules.MainMenu import MainMenu
from Modules.gamestates import gamestate

def ElevatedBlocks():
    #Initialization
    
    RunE = True
    Bottom = 500
    Allblock = DrawingBlocksElevated()
    slingleftx1, slinglefty1 = 136, 256
    slingleftx2, slinglefty2 = 165, 259
    slingrightx1, slingrighty1 = 914, 255
    slingrightx2, slingrighty2 = 935, 253
    ScoreP1 = 0
    ScoreP2 = 0
    
    BackButton = Button(10, 10, Backbuttonimage)
    BackButton.clicked = False
   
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
    chance=0
    #Choosing the first player
    if firstplayer == "left":
        leftactive = True
    else:
        rightactive = True
    birdselected=None    
    if gamestate.elevated:
        MainMenuChannel.stop()
        ElevatedChannel.play(Elevatedbgtrack, loops=-1)
        
    while RunE:
        py.display.set_caption("ElevatedBlocks")
        screen.blit(BgElevatedBlocks, (0, 0))
        drawSling(0, 0, "elevated")
        
        for block in Allblock:
            block.draw()
       
        
        Player1scoretext=Font.render("P1:"+str(ScoreP1),True,"Blue")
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
                ispulling=False
                islaunced = True
               
                startx=Birdtouse.rect.centerx
                starty=Birdtouse.rect.centery
                midpoint_x = (slingleftx1 + slingleftx2) // 2 if leftactive else (slingrightx1 + slingrightx2) // 2
                midpoint_y = (slinglefty1 + slinglefty2) // 2 if leftactive else (slingrighty1 + slingrighty2) // 2
                velo =velocalculation(Birdtouse.rect.centerx,Birdtouse.rect.centery,midpoint_x,midpoint_y)
                velo[0]*=0.9
                velo[1]*=0.9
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
        #Pulling mechanism .Drawing lines between sling and bird and also drawing the dots        
        if ispulling and Birdtouse: 
            if leftactive:
                midpoint_x = (slingleftx1 + slingleftx2) // 2
                midpoint_y = (slinglefty1 + slinglefty2) // 2
                Velo=velocalculation(Birdtouse.rect.centerx,Birdtouse.rect.centery,midpoint_x,midpoint_y)
                SLingdots(Birdtouse.rect.centerx,Birdtouse.rect.centery,Velo,gravity,0.9,"elevated")
                py.draw.line(screen, "black", (slingleftx1, slinglefty1), 
                            (Birdtouse.rect.centerx, Birdtouse.rect.centery), 5)
                py.draw.line(screen, "black", (slingleftx2, slinglefty2), 
                            (Birdtouse.rect.centerx, Birdtouse.rect.centery), 5)
            else:
                midpoint_x = (slingrightx1 + slingrightx2) // 2
                midpoint_y = (slingrighty1 + slingrighty2) // 2
                Velo=velocalculation(Birdtouse.rect.centerx,Birdtouse.rect.centery,midpoint_x,midpoint_y)
                SLingdots(Birdtouse.rect.centerx,Birdtouse.rect.centery,Velo,gravity,0.9,"elevated")

                py.draw.line(screen, "black", (slingrightx1, slingrighty1), 
                            (Birdtouse.rect.centerx, Birdtouse.rect.centery), 5)
                py.draw.line(screen, "black", (slingrightx2+10, slingrighty2), 
                            (Birdtouse.rect.centerx, Birdtouse.rect.centery), 5)
        
        #Projectile motion
        if islaunced and velo is not None and  Birdtouse and not ispulling:
            time+=0.010
            distx=velo[0]*time
            disty=velo[1]*time+(0.5*10*(time**2))
            newx=round(distx+startx)
            newy=round(starty+disty)
            Birdtouse.rect.centerx=newx
            Birdtouse.rect.centery=newy
            #Bird dead conditions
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
                        Allblock.remove(block)
                        #Winner deciding logic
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
                            RunE=False
                           
                        if L!=0 and R==0:
                            gamestate.winner = "left"
                            gamestate.changestate("winner")
                            RunE=False
                           
                    birddead = True
                    break  # Only one collision per bird
        #drawing the outline around the blocks    
        r1=Blockalive(Allblock,"right1")
        r2=Blockalive(Allblock,"right2")
        r3=Blockalive(Allblock,"right3")
        r4=Blockalive(Allblock,"right4")
        if r1:
            py.draw.rect(screen, "Blue", (636, 225, 60, 60), 5)

        if r2:
            py.draw.rect(screen, "Blue", (993, 5, 60, 60), 5)

        if r3 and r4:
            py.draw.rect(screen, "Blue", (541, 350, 60, 110), 5)
        elif r3 and not r4:
            py.draw.rect(screen, "Blue", (541, 400, 60, 60), 5)
        elif not r3 and r4:
            py.draw.rect(screen, "Blue", (541, 350, 60, 60), 5)

        l1=Blockalive(Allblock,"left1")
        l2=Blockalive(Allblock,"left2")
        l3=Blockalive(Allblock,"left3")
        l4=Blockalive(Allblock,"left4")
        if l1:
            py.draw.rect(screen,"red",(502,22,60,60),5)
        if l2:
            py.draw.rect(screen,"red",(125,47,60,60),5)
        if l3 and l4:
            py.draw.rect(screen,"red",(636,350,60,110),5)     
        elif l3 and not l4:
             py.draw.rect(screen,"red",(636,400,60,60),5)
        elif not l3 and l4:
            py.draw.rect(screen,"red",(636,350,60,60),5)

        #Drawing back button and its implementation
        if not BackButton.clicked:
            BackButton.draw()
        if BackButton.clicked:
            BackButton.clicked=False
            thing=Backiebackie("elevated",Allblock)
            if thing=="mainmenu":
                ElevatedChannel.stop()
                MainMenu()
                return
            elif thing=="replay":
                ElevatedBlocks()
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