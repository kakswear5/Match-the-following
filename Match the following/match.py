import pygame
pygame.init()


screen=pygame.display.set_mode((600,600))
screen.fill((255,255,255))
pygame.display.update()


subwaysurfer=pygame.image.load("subwaysurfer.png")
Templerun=pygame.image.load("Templerun.png")
ludo=pygame.image.load("ludo.png")
candycrush=pygame.image.load("candycrush.jpg")


screen.blit(subwaysurfer,(150,100))
screen.blit(Templerun,(150,200))
screen.blit(ludo,(150,300))
screen.blit(candycrush,(150,400))


font=pygame.font.SysFont("Times New Roman",37)

text1=font.render("candycrush",True,(0,0,0))
text2=font.render("subwaysurfer",True,(0,0,0))
text3=font.render("Templerun",True,(0,0,0))
text4=font.render("ludo",True,(0,0,0))

screen.blit(text1,(350,100))
screen.blit(text2,(350,200))
screen.blit(text3,(350,300))
screen.blit(text4,(350,400))

pygame.display.update()

while True:
    event=pygame.event.poll()
    if event.type == pygame.MOUSEBUTTONDOWN:
        pos=pygame.mouse.get_pos()
        pygame.draw.circle(screen,(0,0,0),(pos),19,0)
        pygame.display.update
    if event.type == pygame.MOUSEBUTTONUP:
        pos2=pygame.mouse.get_pos()
        pygame.draw.line(screen,(0,0,0),(pos),(pos2),5)
        pygame.draw.circle(screen,(0,0,0),(pos2),19,0)
        pygame.display.update() 
    if event.type == pygame.QUIT:
        pygame.quit()
        quit()


    pygame.display.update()

    #done