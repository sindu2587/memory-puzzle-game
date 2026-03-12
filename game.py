import pygame
import random
from settings import *
from cards import Card

class MemoryGame:

    def __init__(self,screen):

        self.screen=screen
        self.font=pygame.font.SysFont("arial",40)
        self.big_font=pygame.font.SysFont("arial",70)

        self.state="start"

        self.start_button=pygame.Rect(WIDTH//2-120,420,240,70)
        self.play_again_button=pygame.Rect(WIDTH//2-120,460,240,70)

        self.reset()

    def reset(self):

        values=list(range(1,9))*2
        random.shuffle(values)

        self.cards=[]
        index=0

        for r in range(ROWS):
            for c in range(COLS):

                x=250+c*(CARD_SIZE+PADDING)
                y=150+r*(CARD_SIZE+PADDING)

                self.cards.append(Card(x,y,values[index]))
                index+=1

        self.selected=[]
        self.start_time=pygame.time.get_ticks()

        self.win=False
        self.game_over=False

        self.time_taken = 0   # initialize time_taken


    def handle_click(self,pos):

        # START PAGE
        if self.state=="start":

            if self.start_button.collidepoint(pos):
                self.state="game"
                self.reset()

            return


        # RESULT PAGE
        if self.state=="result":

            if self.play_again_button.collidepoint(pos):
                self.state="start"

            return


        if self.game_over:
            return


        # GAME CLICK
        for card in self.cards:

            if card.rect.collidepoint(pos) and not card.revealed:

                card.revealed=True
                self.selected.append(card)

                if len(self.selected)==2:

                    pygame.time.wait(400)

                    if self.selected[0].value==self.selected[1].value:

                        self.selected[0].matched=True
                        self.selected[1].matched=True

                    else:

                        self.selected[0].revealed=False
                        self.selected[1].revealed=False

                    self.selected=[]


        # CHECK WIN
        if all(c.matched for c in self.cards):

            self.win=True
            self.game_over=True

            self.time_taken=(pygame.time.get_ticks()-self.start_time)//1000

            self.state="result"


    def update(self):

        if self.state!="game":
            return

        time_passed=(pygame.time.get_ticks()-self.start_time)//1000

        if time_passed>=TIME_LIMIT:
            self.state="result"
            self.game_over=False  # in case time runs out without winning
            self.win=False
            self.time_taken = TIME_LIMIT


    # COLORFUL START BACKGROUND
    def draw_gradient(self):

        for y in range(HEIGHT):

            r=200-int(y*0.2)
            g=150+int(y*0.1)
            b=255-int(y*0.1)

            pygame.draw.line(self.screen,(r,g,b),(0,y),(WIDTH,y))


    def draw(self):

        # START PAGE
        if self.state=="start":

            self.draw_gradient()

            # Title centered
            title=self.big_font.render("Memory Puzzle Game",True,(60,60,60))
            title_rect = title.get_rect(center=(WIDTH//2, HEIGHT//2 - 100))
            self.screen.blit(title, title_rect)

            # Start button
            pygame.draw.rect(self.screen,(255,120,150),self.start_button,border_radius=25)

            # Start button text centered
            text=self.font.render("START GAME",True,(255,255,255))
            text_rect = text.get_rect(center=self.start_button.center)
            self.screen.blit(text, text_rect)

            return


        # GAME PAGE
        if self.state=="game":

            self.screen.fill((25,25,40))

            for card in self.cards:
                card.draw(self.screen,self.font)

            time_left=TIME_LIMIT-(pygame.time.get_ticks()-self.start_time)//1000

            timer=self.font.render(f"Time: {max(0,time_left)}",True,(255,255,255))

            self.screen.blit(timer,(30,30))


        # RESULT PAGE
        if self.state=="result":

            self.screen.fill((30,30,50))

            # Win or Lose message centered
            if self.win:
                result_text = self.big_font.render("YOU WIN!", True, (255,150,150))
            else:
                result_text = self.big_font.render("YOU LOSE!", True, (255,50,50))
            result_rect = result_text.get_rect(center=(WIDTH//2, HEIGHT//2 - 100))
            self.screen.blit(result_text, result_rect)

            # Score / time centered
            score_text = self.font.render(f"Your Time: {self.time_taken} sec", True, (255,255,255))
            score_rect = score_text.get_rect(center=(WIDTH//2, HEIGHT//2))
            self.screen.blit(score_text, score_rect)

            # Play again button
            pygame.draw.rect(self.screen,(100,200,150),self.play_again_button,border_radius=20)

            # Button text centered
            restart_text = self.font.render("PLAY AGAIN", True, (255,255,255))
            restart_rect = restart_text.get_rect(center=self.play_again_button.center)
            self.screen.blit(restart_text, restart_rect)