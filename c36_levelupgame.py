import random
import pygame
pygame.init()
screen=pygame.display.set_mode((400,400))
pygame.display.set_caption("Yippee")
clock=pygame.time.Clock()
bgimg=pygame.transform.scale(pygame.image.load("Picture1.png"),(400,400))
font=pygame.font.SysFont("Comic Sans Ms",99)
class Sprite1(pygame.sprite.Sprite):
    def __init__(self,color,height,width):
        super().__init__()
        self.image=pygame.Surface([width,height])
        self.image.fill(color)
        self.rect=self.image.get_rect()
    def move(self,xc,yc):
        self.rect.x=max(min(self.rect.x+xc,370),0)
        self.rect.y=max(min(self.rect.y+yc,370),0)
allsp=pygame.sprite.Group()
sp1=Sprite1(pygame.Color("blue"),30,5)
sp1.rect.x=random.randint(0,390)
sp1.rect.y=random.randint(0,360)
sp2=Sprite1(pygame.Color("red"),5,30)
sp2.rect.x=random.randint(0,360)
sp2.rect.y=random.randint(0,390)
allsp.add(sp1,sp2)
caw=False
while True:
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            pygame.quit()
            break
    if not caw:
        keys=pygame.key.get_pressed()
        xe=(keys[pygame.K_RIGHT]-keys[pygame.K_LEFT])*5
        ye=(keys[pygame.K_DOWN]-keys[pygame.K_UP])*5
        sp1.move(xe,ye)
        if sp1.rect.colliderect(sp2.rect):
            allsp.remove(sp2)
            caw=True
    screen.fill((50,100,200))
    screen.blit(bgimg,(0,0))
    allsp.draw(screen)
    if caw:
        wintext=font.render("yippee",True,pygame.Color("blue"))
        screen.blit(wintext,(0,0))
    pygame.display.flip()
    clock.tick(240)