#Imports
import pygame
import sys
import time
import random

#Game Window
SCREEN_HEIGHT = 650
SCREEN_WIDTH = 1250
FPS = 60

#special variables for sizing
sprite_multiplier = 4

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
            pressed_Keys = pygame.key.get_pressed()
            if pressed_Keys[pygame.K_t]:
                self.gameStateManager.set_state('open_world')

            self.states[self.gameStateManager.get_state()].run()

            pygame.display.update()
            self.clock.tick(FPS)

# Object class, works as a parent for every object in the game
class Object:
    def __init__(self, screen, x, y, name):
        self.name = name
        self.display = screen
        self.x = x
        self.y = y
    def debug_call(self):
        print("Hi!")
    def draw(self):
        self.display.blit(self.sprite,(self.x,self.y))

#Object subclasses, as in Player, Destructable, Enemy
class Player(Object):
    def __init__(self, screen, x, y, sprite_filename):
        self.sprite = pygame.image.load(sprite_filename)
        self.sprite = pygame.transform.scale(self.sprite, (self.sprite.get_width()*sprite_multiplier,self.sprite.get_height()*sprite_multiplier))
        self.display = screen
        self.x = x
        self.y = y
        self.debug_call()

class Destructable(Object):
    def __init__(self, screen, x, y, sprite_filename, break_time):
        self.display = screen
        self.sprite = pygame.image.load(sprite_filename)
        self.sprite = pygame.transform.scale(self.sprite, (self.sprite.get_width() * sprite_multiplier, self.sprite.get_height() * sprite_multiplier))
        self.x = x
        self.y = y
        self.break_time = break_time

#Open world gameplay
class Open_world:
    def __init__(self, display, gameStateManager):
        self.font1 = pygame.font.SysFont("comicsansms", 28)
        self.display = display
        self.gameStateManager = gameStateManager
        self.speed = 3
        self.player = Player(self.display, 0, 0, "graphics/player1_down_idle.png")
        self.treeList = []
        for i in range(random.randint(2, 10)):
            self.tree = Destructable(self.display, random.randint(0,self.display.get_width()), random.randint(0,self.display.get_height()), "graphics/tree.png", 50)
            self.treeList.append(self.tree)

    def run(self):
        self.display.fill((92, 182, 138))
        self.player.draw()

        for self.tree in self.treeList:
            self.tree.draw()

        pressedKeys = pygame.key.get_pressed()
        if pressedKeys[pygame.K_RIGHT]:
            self.player.x += self.speed
        if pressedKeys[pygame.K_LEFT]:
            self.player.x -= self.speed
        if pressedKeys[pygame.K_UP]:
            self.player.y -= self.speed
        if pressedKeys[pygame.K_DOWN]:
            self.player.y += self.speed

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