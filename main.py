import pygame
from settings import *
from game import MemoryGame

pygame.init()

screen = pygame.display.set_mode((WIDTH,HEIGHT),pygame.RESIZABLE)

pygame.display.set_caption("Memory Puzzle Game")

clock = pygame.time.Clock()

game = MemoryGame(screen)

running = True

while running:

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.MOUSEBUTTONDOWN:
            game.handle_click(event.pos)

    game.update()
    game.draw()

    pygame.display.update()

    clock.tick(60)

pygame.quit()