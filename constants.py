import pygame as py

# Screen dimensions
ScreenWidth = 1200  
ScreenHeight = 600  

# Loading screen
barwidth = 400
barheight = 40
barx = 400
bary = 250

# Block size
size = 64


# Initialize pygame
py.init()
screen = py.display.set_mode((ScreenWidth, ScreenHeight))
Clock = py.time.Clock()

# Fonts
Font = py.font.Font("AngryBirdsFont.ttf", 50)
LoadingScreenFont = py.font.Font("AngryBirdsFont.ttf", 80)
InputTextfont = py.font.SysFont(None, 30)


# Music and sound
MainMenutrack = py.mixer.Sound("music/MainMenusound.mp3")
Spacebgtrack = py.mixer.Sound("music/GameSoundSpace.mp3")
Airbgtrack = py.mixer.Sound("music/AirSound.mp3")
Elevatedbgtrack = py.mixer.Sound("music/ElevatedSound.mp3")
MainMenuChannel = py.mixer.Channel(0)
SpaceChannel = py.mixer.Channel(1)
AirChannel = py.mixer.Channel(2)
ElevatedChannel = py.mixer.Channel(3)




# Player names
Player1 = ''
Player2 = ''

#Loadingimages and text
LoadingText=LoadingScreenFont.render("LOADING",True,"black")
LoadingTextrect=LoadingText.get_rect(center=((2*barx+barwidth)/2,bary-50))
screen=py.display.set_mode((ScreenWidth,ScreenHeight))  
Startbutton=py.image.load("media/StartButton.png").convert_alpha()
Startbutton = py.transform.scale(Startbutton, (400, 160))
bg=py.image.load("media/Loadingbg.jpg")
bg = py.transform.scale(bg, (ScreenWidth, ScreenHeight)) 
MainMenuBg=py.image.load("media/BackgroundMainMenu.jpg")
MainMenuBg=py.transform.scale(MainMenuBg, (ScreenWidth, ScreenHeight))
BgAirBlocks=py.image.load("media/AirBlocks.jpeg")
BgAirBlocks=py.transform.scale(BgAirBlocks, (ScreenWidth, ScreenHeight))
MBgAirBlocks=py.transform.scale(BgAirBlocks,(150,113))  
BgElevatedBlocks=py.image.load("media/Elevatedblocks.jpeg")
BgElevatedBlocks=py.transform.scale(BgElevatedBlocks, (ScreenWidth, ScreenHeight))
MBgElevatedBlocks=py.transform.scale(BgElevatedBlocks,(180,135))
BgSpace=py.image.load("media/BackgroundSpace.jpg")
BgSpace=py.transform.scale(BgSpace, (ScreenWidth, ScreenHeight))
MBgSpace=py.transform.scale(BgSpace,(150,113))
BgResult=py.image.load("media/BgResult.jpg")
BgResult=py.transform.scale(BgResult,(ScreenWidth,ScreenHeight))
PlayerText=py.image.load("media/PlayerTextbox.png").convert_alpha()
PlayerText=py.transform.scale(PlayerText,(250,150))
exitbutton=py.image.load("media/Exitbutton.png")
exitbutton=py.transform.scale(exitbutton,(300,150))
menubutton=py.image.load("media/MenuButton.png")
menubutton=py.transform.scale(menubutton,(300,150))

Backbuttonimage=py.image.load("media/Backimage.png")
Backbuttonimage=py.transform.scale(Backbuttonimage,(70,70))
Playbuttonimage=py.image.load("media/Playbuttonimage.png")
Playbuttonimage=py.transform.scale(Playbuttonimage,(150,150))
Replaybuttonimage=py.image.load("media/Replayimage.png")
Replaybuttonimage=py.transform.scale(Replaybuttonimage,(100,100))
MainMenuButonimage=py.image.load("media/Menuimage.png")
MainMenuButonimage=py.transform.scale(MainMenuButonimage,(100,100))
Musiconimage=py.image.load("media/MusicOnimage.png")
Musiconimage=py.transform.scale(Musiconimage,(100,100))
Musicoffimage=py.image.load("media/MusicOffimage.png")
Musicoffimage=py.transform.scale(Musicoffimage,(100,100))
Settingsbuttonimage=py.image.load("media/SettingsButton.png")
Settingsbuttonimage=py.transform.scale(Settingsbuttonimage,(80,80))
Settingsmenuimage=py.image.load("media/Settingsmenu.png")
Settingsmenuimage=py.transform.scale(Settingsmenuimage,(800,500))
Sling=py.image.load("media/sling.png")
Sling=py.transform.scale(Sling,(80,160))