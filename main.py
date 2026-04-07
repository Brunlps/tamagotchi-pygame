import pygame
from pet import Tamagotchi

pygame.init()


pygame.display.set_caption("Tamagotchi Game")
screen = pygame.display.set_mode((800, 600))


tamagotchi1 = Tamagotchi("Lulu", "Dragão")

game_init = False
while not game_init:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            game_init = True

    screen.fill((0, 0, 0))
    tamagotchi1.status()
    pygame.display.flip()

pygame.quit()