import pygame
import time

pygame.init()

WIDTH = 1300
HEIGHT = 800

screen = pygame.display.set_mode((WIDTH, HEIGHT))

pygame.display.set_caption("Back To School, UGH!")

alarm = pygame.image.load("images/alarm.png")
alarm = pygame.transform.scale(alarm, (WIDTH, HEIGHT))
bts = pygame.image.load("images/back_to_school.jpg")
bts = pygame.transform.scale(bts, (WIDTH, HEIGHT))
boredom = pygame.image.load("images/boredom.png")


while True:
    #displaying (first image
    screen.fill((255, 255, 255))
    screen.blit(bts, (0,0))
    pygame.display.update()
    time.sleep(3)

    screen.fill((255, 255, 255))
    screen.blit(alarm, (0,0))
    pygame.display.update()
    time.sleep(3)



    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            exit(0)
        
