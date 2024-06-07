import pygame
import sys
import time
import random

#Game Window
SCREEN_HEIGHT = 800
SCREEN_WIDTH = 1550
FPS = 60

class Game:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode()
import pygame
import sys
import time
import random

#Game Window
SCREEN_HEIGHT = 800
SCREEN_WIDTH = 1550
FPS = 60

class Game:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode()
        self.clock = pygame.time.Clock()
    def run(self):
        while True:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
            pygame.display.update()
            self.clock.tick(FPS)
if name __name__ == '__main__':
    game = Game()
    game.run()