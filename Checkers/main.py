import pygame
pygame.init()
from checkers import *

screen = pygame.display.set_mode(sizes.SCREEN)
pygame.display.set_caption("Шашки © Степан Аникеев")
game_surface = pygame.Surface(sizes.GAME_SURFACE)

def start_game():
    tiles = Tiles(game_surface)
    pieces = Pieces(game_surface)
    actionController = ActionController(game_surface, tiles, pieces)
    return tiles, pieces, actionController

tiles, pieces, actionController = start_game()

clock = pygame.time.Clock()
run = True
while run:
    clock.tick(60)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_r:
                tiles, pieces, actionController = start_game()
        else:
            actionController.give_event(event)

    game_surface.fill((0, 0, 0))
    actionController.draw()
    screen.blit(game_surface, coordinates.GAME_SURFACE)
    pygame.display.update()

pygame.quit()