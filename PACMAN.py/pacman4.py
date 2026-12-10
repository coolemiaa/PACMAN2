import pygame
from pygame.locals import *
import random
pygame.init()
screen=pygame.display.set_mode((600,600))
pygame.display.set_caption('pacman game')

pacmanx=300
pacmany=300
speed=1
radius=30
score=0
food=[]
for i in range(21):
    x=random.randint(50,550)
    y=random.randint(50,550)
    food.append([x,y])
font = pygame.font.SysFont('Times New Roman', 36)
run=True
while run:
    screen.fill('black')
    for i in pygame.event.get():
            
            if i.type == pygame.QUIT:
                run = False
    pygame.draw.circle(screen,'yellow',(pacmanx,pacmany),radius)
    keys= pygame.key.get_pressed()
    if keys[pygame.K_UP]:
        pacmany= pacmany-1
    if keys[pygame.K_DOWN]:
            pacmany= pacmany+1
    if keys[pygame.K_LEFT]:
            pacmanx= pacmanx-1
    if keys[pygame.K_RIGHT]:
            pacmanx= pacmanx+1

    for i in food:
          pygame.draw.circle(screen,'white',i,4)
          
    for a in food[:]:
          dist = ((pacmanx - a[0])**2 + (pacmany - a[1])**2)**0.5
          if dist < radius:
                food.remove(a)
                
                score = score + 1
        
    
    scoretext= font.render('score=' +str(score), True, 'purple')
    screen.blit(scoretext,(100,100))

    if score==21:
          winningtext=font.render('you won the game!!!', True, 'pink')
          screen.blit(winningtext,(200,300))
    

    pygame.display.update()
         
 