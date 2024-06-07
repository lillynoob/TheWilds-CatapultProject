#Imports
import pygame
import sys
import time
import random

#Game Window
SCREEN_HEIGHT = 650
SCREEN_WIDTH = 1250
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
            pressed_Keys = pygame.key.get_pressed()
            if pressed_Keys[pygame.K_t]:
                self.gameStateManager.set_state('open_world')

            self.states[self.gameStateManager.get_state()].run()

            pygame.display.update()
            self.clock.tick(FPS)

# Object class, works as a parent for every object in the game
class Object:
    def __init__(self, screen, x, y, name, sprite_filename):
        self.name = name
        self.sprite = pygame.image.load(sprite_filename)
        self.sprite = pygame.transform.scale(self.sprite, (self.sprite.get_width()*2,self.sprite.get_height()*2))
        self.display = screen
        self.x = x
        self.y = y
    def call_self(self):
        print("Hi, my name is", self.name)
    def draw(self):
        self.display.blit(self.sprite,(self.x,self.y))
    def hit_by(self, body):
        object_hit_box = pygame.rect(self.x,self.y,self.sprite.get_width(),self.sprite.get_height())
        return object_hit_box.collidepoint(body.x,body.y)

#Open world gameplay
class Open_world:

    def __init__(self, display, gameStateManager):
        self.font1 = pygame.font.SysFont("comicsansms", 28)
        self.display = display
        self.gameStateManager = gameStateManager
        self.speed = 3
        self.new_obj = Object(self.display, self.display.get_width()/2, self.display.get_height()/2, "John", "graphics/TESTPLAYER.png")
        self.treeList = []
        for i in range(random.randint(5, 20)):
            tree_x = 0
            tree_y = 0
            self.tree = Object(self.display, tree_x, tree_y, "Tree", "graphics/TESTTREE.png")
            for prev_tree in self.treeList:
                while self.tree.hit_by(prev_tree):
                    tree_x = random.randint(0, self.display.get_width())
                    tree_y = random.randint(0, self.display.get_height())
            self.tree = Object(self.display, tree_x, tree_y, "Tree", "graphics/TESTTREE.png")
            self.treeList.append(self.tree)

    def run(self):
        self.display.fill('blue')
        self.new_obj.draw()

        for self.tree in self.treeList:
            self.tree.draw()

        pressedKeys = pygame.key.get_pressed()
        if pressedKeys[pygame.K_RIGHT]:
            self.new_obj.x += self.speed
        if pressedKeys[pygame.K_LEFT]:
            self.new_obj.x -= self.speed
        if pressedKeys[pygame.K_UP]:
            self.new_obj.y -= self.speed
        if pressedKeys[pygame.K_DOWN]:
            self.new_obj.y += self.speed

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