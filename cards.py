import pygame
from settings import *

class Card:

    def __init__(self,x,y,value):
        self.rect = pygame.Rect(x,y,CARD_SIZE,CARD_SIZE)
        self.value = value
        self.revealed = False
        self.matched = False

    def draw(self,screen,font):

        if self.revealed or self.matched:

            pygame.draw.rect(screen,CARD_FRONT,self.rect)

            text = font.render(str(self.value),True,(0,0,0))
            screen.blit(text,(self.rect.x+35,self.rect.y+30))

        else:
            pygame.draw.rect(screen,CARD_BACK,self.rect)