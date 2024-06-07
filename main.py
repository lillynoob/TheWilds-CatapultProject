#Imports
import pygame
import sys
import time
import random

#Game Window
SCREEN_HEIGHT = 800
SCREEN_WIDTH = 1550
FPS = 60

#Loading/building Game
class Game:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        self.clock = pygame.time.Clock()

        self.gameStateManager = GameStateManager('start')
        self.open_world = Open_world(self.screen, self.gameStateManager)
        self.start = Start(self.screen, self.gameStateManager)

        self.states = {'start':self.start, 'open_world':self.open_world}
    def run(self):
        while True:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                if event.type == pygame.KEYDOWN:
                    self.gameStateManager.set_state('open_world')

            self.states[self.gameStateManager.get_state()].run()

            pygame.display.update()
            self.clock.tick(FPS)

#Open world gameplay
class Open_world:
    def __init__(self, display, gameStateManager):
        self.font1 = pygame.font.SysFont("comicsansms", 28)
        self.display = display
        self.gameStateManager = gameStateManager
    def run(self):
        self.display.fill('blue')
        caption1 = self.font1.render("Got ur dogs out?", True, (0, 0, 0))
        self.display.blit(caption1, (100, 100))

#Start Screen/character chooser
class Start:
    def __init__(self,display,gameStateManager):
        self.display = display
        self.gameStateManager = gameStateManager
    def run(self):
        self.display.fill('red')

#Game state manager for scenes
class GameStateManager:
    def __init__(self,currentState):
        self.currentState = currentState
    def get_state(self):
        return self.currentState
    def set_state(self, state):
        self.currentState = state

if __name__ == '__main__':
    game = Game()
    game.run()