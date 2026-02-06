import pygame
import random
import time

#createarray
p=["","","","","",""]
p[0] = pygame.image.load("images/d1.png")
p[1] = pygame.image.load("images/d2.png")
p[2] = pygame.image.load("images/d3.png")
p[3] = pygame.image.load("images/d4.png")
p[4] = pygame.image.load("images/d5.png")
p[5] = pygame.image.load("images/d6.png")

#EnterDetails
name1=input("Enter name of player 1:")
name2=input("Enter name of player 2:")

#assignrandomvalues
val1=random.randint(1,6)
val2=random.randint(1,6)

#checkconditions
if val1>val2:
   text1= "I"+name1+"win, where is my butter paneer?"

elif val1<val2:
   text2= "I" + name2+"win, where is my mac and cheese?"

else:
   text3 = "It is a DRAW.Let's have pizza."
#createtext
pygame.init()
white = (255, 255, 255)
green = (0, 255, 0)
blue = (0,0,128)
font = pygame.font.Font('freesansbold.ttf',32)

text1=font.render(name1, True, green,blue)
text2=font.render(name2, True, green, blue)
text3=font.render(text3, True, green,blue)

#createrectangle
textRect1 = text1.get_rect()
textRect2 = text2.get_rect()
textRect3 = text3.get_rect()

textRect1.center = (150,100)
textRect2.center = (350,100)
textRect3.center = (250,500)

win = pygame.display.set_mode((600,600))
while True:
     win.fill("black")
     win.blit(text1, textRect1)
     win.blit(text1, textRect1)
     win.blit(text3, textRect3)
     win.blit(p[val1-1],(100,200))
     win.blit(p[val2-1],(300,200))
     time.sleep(5)

     for event in pygame.event.get():
          if event.type == pygame.QUIT:
            pygame.quit()
            quit()


     pygame.display.update()