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
        self.character_selection = Character_selection(self.screen, self.gameStateManager)

        self.states = {'start':self.start, 'open_world':self.open_world, 'character_selection':self.character_selection}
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
        self.hitbox = hitbox = pygame.Rect(self.x,self.y,self.sprite.get_width(),self.sprite.get_height())
    def debug_call(self):
        print("Hi!")
    def draw(self):
        self.display.blit(self.sprite,(self.x,self.y))
    def collides(self,body):
        return hitbox.collidepoint(body.x,body.y)

#Object subclasses, as in Player, Destructable, Enemy
class Player(Object):
    def __init__(self, screen, x, y, sprite_filename, speed):
        self.sprite = pygame.image.load(sprite_filename)
        self.sprite = pygame.transform.scale(self.sprite, (self.sprite.get_width()*sprite_multiplier,self.sprite.get_height()*sprite_multiplier))
        self.display = screen
        self.x = x
        self.y = y
        self.speed = speed
        self.debug_call()

    def Hitbox_Player(self):
        self.hitbox_player = self.sprite.get_rect()



class Destructable(Object):
    def __init__(self, screen, x, y, sprite_filename, break_time):
        self.display = screen
        self.sprite = pygame.image.load(sprite_filename)
        self.sprite = pygame.transform.scale(self.sprite, (self.sprite.get_width() * sprite_multiplier, self.sprite.get_height() * sprite_multiplier))
        self.x = x
        self.y = y
        self.break_time = break_time
        self.player_stop = False
        self.hitbox = pygame.Rect(self.x,self.y,self.sprite.get_width(),self.sprite.get_height())


    def Hitbox_object(self):
        self.hitbox_object = self.sprite.get_rect()


#Open world gameplay
class Open_world:
    def __init__(self, display, gameStateManager):
        self.font1 = pygame.font.SysFont("comicsansms", 28)
        self.display = display
        self.gameStateManager = gameStateManager
        self.player = Player(self.display, 0, 0, "graphics/player1_down_idle.png", 5)
        first_tree = Destructable(self.display, 0, 0, "graphics/tree2.png", 5)
        self.treeList = []
        self.treeList.append(first_tree)
        print(self.treeList)
        new_tree_x = random.randint(0, self.display.get_width())
        new_tree_y = random.randint(0, self.display.get_height())
        for i in range(random.randint(10,20)):
            for trees in self.treeList:
                hitbox = pygame.Rect(trees.x,trees.y,trees.sprite.get_width(),trees.sprite.get_height())
                while hitbox.collidepoint(new_tree_x,new_tree_y):
                    new_tree_x = random.randint(0,self.display.get_width())
                    new_tree_y = random.randint(0,self.display.get_height())
            new_tree = Destructable(self.display, new_tree_x, new_tree_y, "graphics/tree2.png", 5)
            self.treeList.append(new_tree)

        print(self.treeList)



    def run(self):
        self.display.fill((92, 182, 138))
        self.player.draw()

        for tree in self.treeList:
            tree.draw()
            if tree.hitbox.collidepoint(pygame.mouse.get_pos()) and pygame.mouse.get_pressed()[0]:
                self.treeList.remove(tree)






        pressedKeys = pygame.key.get_pressed()
        if pressedKeys[pygame.K_RIGHT]:
            self.player.x += self.player.speed
        if pressedKeys[pygame.K_LEFT]:
            self.player.x -= self.player.speed
        if pressedKeys[pygame.K_UP]:
            self.player.y -= self.player.speed
        if pressedKeys[pygame.K_DOWN]:
            self.player.y += self.player.speed


class Character_selection:
    def __init__(self,display,gameStateManager):
        self.display = display
        self.gameStateManager = gameStateManager


#Start Screen/character chooser
class Start:
    def __init__(self, x , y, display, gameStateManager):
        self.x = x
        self.y = y
        self.display = display
        self.gameStateManager = gameStateManager

    def run(self):
        self.display.fill('red')
        self.character_button = pygame.image.load('graphics/characters_up.png')
        self.character_button_down = pygame.image.load('graphics/characters_down.png')
        current_image = self.character_button
        current_image = pygame.transform.scale(current_image, (self.character_button.get_width()*10,self.character_button.get_height()*8))
        self.hitbox = pygame.Rect(self.x, self.y, self.character_button.get_width(), self.character_button.get_height())
        if self.hitbox.collidepoint(pygame.mouse.get_pos()) and pygame.mouse.get_pressed()[0]:
            current_image = self.character_button_down
        self.display.blit(current_image, (SCREEN_WIDTH / 2 - self.character_button.get_width() / 2, SCREEN_HEIGHT / 1.5))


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