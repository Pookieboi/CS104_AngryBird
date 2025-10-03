import pygame as py
import math
import random
from constants import *
from Modules.Blocks import Blocks
#Drawing sling for various maps
def drawSling(xstarting, Bottom, Background):
    if Background == "space":
        screen.blit(Sling, (xstarting+(3*size), Bottom-Sling.get_height()+30))
        Slingright = Sling.copy()
        Slingright = py.transform.flip(Slingright, True, False)
        screen.blit(Slingright, (ScreenWidth-xstarting-(3*size)-Sling.get_width(), Bottom-Sling.get_height()))
    elif Background == "elevated":
        SLing = py.transform.scale(Sling, (50,100))
        screen.blit(SLing, (125,240))
        Slingright = SLing.copy()
        Slingright = py.transform.flip(Slingright, True, False)
        screen.blit(Slingright, (907,235))
    elif Background == "Air":
        SLing = py.transform.scale(Sling, (50,100))
        screen.blit(SLing, (120,371))
        Slingright = SLing.copy()
        Slingright = py.transform.flip(Slingright, True, False)
        screen.blit(Slingright, (1035,376))
#Selection of random bird
def Birdselection():
    Birdies = ["red", "black", "blue", "chuck"]
    return random.choice(Birdies)
#selecting the inital player (random)
def Initialplayer():
    Popsie = ["left", "right"]
    return random.choice(Popsie)
#drawing the slingdots
def SLingdots(midx, midy, Velocity, gravity, velocitymultiplier, map):
    color = "white" if map == "space" else "red" if map == "air" else "yellow"
    Vx = velocitymultiplier * Velocity[0]
    Vy = velocitymultiplier * Velocity[1]
   
    for i in range(4):
        time = i
        x = midx + (Vx * time)
        y = midy + (Vy * time) + (0.5 * gravity * (time**2))
        py.draw.circle(screen, color, (x,y), 5)
#Blockalive function for air map as its a list so using this method as i have to draw the outline only if block is alive
def Blockalive(blocks, tag):
    for block in blocks:
        if hasattr(block, "tag") and block.tag == tag:
            return block
    return None
#Unit vector
def unitvector(p1, p2):  
    Px = p2[0] - p1[0]
    Py = p2[1] - p1[1]
    mag = math.sqrt((Px**2) + (Py**2))
    if mag == 0:
        return (0,0)
    return (Px/mag, Py/mag)
#Distance between two points
def distance(xo, yo, x, y):
    dx = x - xo
    dy = y - yo
    return ((dx ** 2) + (dy ** 2)) ** 0.5
#Velocity calculation while pulling and releasing
def velocalculation(birdx, birdy, slingx, slingy):
    ropelengthmax = 90
    velocitymultiplier = 1.8
    Uv = unitvector((birdx, birdy), (slingx, slingy))
    mousedistance = distance(slingx, slingy, birdx, birdy)
    stretch_distance = min(mousedistance, ropelengthmax)
    return [Uv[0] * stretch_distance * velocitymultiplier, 
            Uv[1] * stretch_distance * velocitymultiplier]

def DrawingBlocksspace(xstarting, Bottom, size=64):
    leftBlocks = []
    rightBlocks = []
    blockTypes = ["stone", "ice", "wood"]
    chosen_types = [random.choice(blockTypes) for _ in range(8)]

    # Left Side
    for i in range(2):
        for j in range(4):
            x = xstarting + i * size
            y = Bottom - size * (4 - j)
            leftBlocks.append(Blocks(x, y, chosen_types[i * 4 + j], "left", 64))

    # Right Side
    right_xstart = ScreenWidth - xstarting - 2 * size
    for i in range(2):
        for j in range(4):
            x = right_xstart + i * size
            y = Bottom - size * (4 - j)
            rightBlocks.append(Blocks(x, y, chosen_types[(1-i) * 4 + j], "right", 64))

    return leftBlocks + rightBlocks

def DrawingBlocksElevated():
    leftBlocks = []
    rightBlocks = []
    blockTypes = ["stone", "ice", "wood"]
    chosen_types = [random.choice(blockTypes) for _ in range(4)]
    
    rightBlocks.append(Blocks(641,230,chosen_types[0],"right",50))
    rightBlocks[-1].tag = "right1"
    rightBlocks.append(Blocks(998,10,chosen_types[1],"right",50))
    rightBlocks[-1].tag = "right2"
    rightBlocks.append(Blocks(546,405,chosen_types[2],"right",50))
    rightBlocks[-1].tag = "right3"
    rightBlocks.append(Blocks(546,355,chosen_types[3],"right",50))
    rightBlocks[-1].tag = "right4"

    leftBlocks.append(Blocks(507,27,chosen_types[0],"left",50))
    leftBlocks[-1].tag="left1"
    leftBlocks.append(Blocks(130,52,chosen_types[1],"left",50))
    leftBlocks[-1].tag="left2"
    leftBlocks.append(Blocks(641,405,chosen_types[2],"left",50))
    leftBlocks[-1].tag="left3"
    leftBlocks.append(Blocks(641,355,chosen_types[3],"left",50))
    leftBlocks[-1].tag="left4"

    return leftBlocks + rightBlocks

def DrawingBlocksAir():
    leftBlocks = []
    rightBlocks = []
    blockTypes = ["stone", "ice", "wood"]
    chosen_types = [random.choice(blockTypes) for _ in range(4)]
    
    rightBlocks.append(Blocks(1028,130,chosen_types[0],"right",50))
    rightBlocks.append(Blocks(948,200,chosen_types[1],"right",50))
    rightBlocks.append(Blocks(868,80,chosen_types[2],"right",50))
    rightBlocks.append(Blocks(788,250,chosen_types[3],"right",50))

    leftBlocks.append(Blocks(113,130,chosen_types[0],"left",50))
    leftBlocks.append(Blocks(193,200,chosen_types[1],"left",50))
    leftBlocks.append(Blocks(273,80,chosen_types[2],"left",50))
    leftBlocks.append(Blocks(353,250,chosen_types[3],"left",50))
    
    return leftBlocks + rightBlocks