#Imports
import pygame
import sys
import time
import random

#Game Window
SCREEN_HEIGHT = 650
SCREEN_WIDTH = 1250
FPS = 30

#special variables for sizing
sprite_multiplier = 4


#Loading/building Game
class Game:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        self.clock = pygame.time.Clock()

        pygame.display.set_caption("The Wilds")

        # Material variables
        self.WOOD = 0
        self.STONE = 0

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
            pressed_keys = pygame.key.get_pressed()
            if pressed_keys[pygame.K_t]:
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
    def draw(self):
        self.display.blit(self.sprite,(self.x,self.y))
    def collides(self,body):
        return self.hitbox.collidepoint(body.x,body.y)

#Object subclasses, as in Player, Destructable, Enemy
class Player(Object):
    def __init__(self, screen, x, y, speed):
        self.filenames = ["graphics/player1_down_idle.png", "graphics/player1_up_idle.png", "graphics/player1_side_idle.png"]
        self.sprite = pygame.image.load(self.filenames[0])
        self.sprite = pygame.transform.scale(self.sprite, (self.sprite.get_width()*sprite_multiplier,self.sprite.get_height()*sprite_multiplier))

        self.down = self.sprite
        self.up = pygame.image.load(self.filenames[1])
        self.up = pygame.transform.scale(self.up, (self.up.get_width() * sprite_multiplier, self.up.get_height() * sprite_multiplier))

        self.left = pygame.image.load(self.filenames[2])
        self.left = pygame.transform.scale(self.left, (self.left.get_width() * sprite_multiplier, self.left.get_height() * sprite_multiplier))

        self.right = pygame.image.load(self.filenames[2])
        self.right = pygame.transform.scale(self.right, (self.right.get_width() * sprite_multiplier, self.right.get_height() * sprite_multiplier))
        self.right = pygame.transform.flip(self.right, True, False)

        self.display = screen
        self.x = x
        self.y = y
        self.speed = speed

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


#Open world gameplay, breaking wood and stone
class Open_world:
    def __init__(self, display, gameStateManager):
        self.font1 = pygame.font.SysFont("comicsansms", 28)
        self.display = display
        self.gameStateManager = gameStateManager
        self.player = Player(self.display, 0, 0, 10)
        first_rock = Destructable(self.display, random.randint(0,self.display.get_width()), random.randint(0,self.display.get_height()), "graphics/rock.png", 5)
        first_tree = Destructable(self.display, random.randint(0,self.display.get_width()), random.randint(0,self.display.get_height()), "graphics/tree.png", 2)
        self.treeList = []
        self.treeList.append(first_tree)
        self.rockList = []
        self.rockList.append(first_rock)

        new_tree_x = random.randint(0, self.display.get_width())
        new_tree_y = random.randint(0, self.display.get_height())
        for i in range(random.randint(4, 8)):
            for trees in self.treeList:
                hitbox = pygame.Rect(trees.x, trees.y, trees.sprite.get_width(), trees.sprite.get_height())
                while hitbox.collidepoint(new_tree_x, new_tree_y):
                    new_tree_x = random.randint(0, self.display.get_width())
                    new_tree_y = random.randint(0, self.display.get_height())
            new_tree = Destructable(self.display, new_tree_x, new_tree_y, "graphics/tree.png", 5)
            self.treeList.append(new_tree)


        new_rock_x = random.randint(0, self.display.get_width())
        new_rock_y = random.randint(0, self.display.get_height())
        for i in range(random.randint(2, 6)):
            for rocks in self.rockList:
                hitbox = pygame.Rect(rocks.x, rocks.y, rocks.sprite.get_width(), rocks.sprite.get_height())
                while hitbox.collidepoint(new_rock_x, new_rock_y):
                    new_rock_x = random.randint(0, self.display.get_width())
                    new_rock_y = random.randint(0, self.display.get_height())
            new_rock = Destructable(self.display, new_rock_x, new_rock_y, "graphics/rock.png", 5)
            self.rockList.append(new_rock)

        global font
        font = pygame.font.SysFont("helveticams", 28)

        self.wood_score = font.render("Wood: " + str(0) + " Stone: " + str(0), True, (0,0,0))
        self.bg = pygame.image.load("graphics/forestbg.png")
        self.bg = pygame.transform.scale(self.bg, ((self.bg.get_width() * sprite_multiplier), (self.bg.get_height() * sprite_multiplier)))


    def run(self):
        self.display.fill((92, 182, 138))
        self.display.blit(self.bg, (0, 0))

        self.player.draw()

        for rock in self.rockList:
            rock.draw()
        for tree in self.treeList:
            tree.draw()

        if pygame.mouse.get_pressed()[0]:
            for tree in self.treeList:
                if tree.hitbox.collidepoint(pygame.mouse.get_pos()):
                    self.treeList.remove(tree)
                    game.WOOD += 1
            for rock in self.rockList:
                if rock.hitbox.collidepoint(pygame.mouse.get_pos()):
                    self.rockList.remove(rock)
                    game.STONE += 1

        self.wood_score = font.render(("Wood: " + str(game.WOOD) + " Stone: " + str(game.STONE)), True, (0,0,0))
        self.display.blit(self.wood_score, (100, 100))

        pressedKeys = pygame.key.get_pressed()
        if pressedKeys[pygame.K_RIGHT] or pressedKeys[pygame.K_d]:
            self.player.x += self.player.speed
            self.player.sprite = self.player.right
        if pressedKeys[pygame.K_LEFT] or pressedKeys[pygame.K_a]:
            self.player.x -= self.player.speed
            self.player.sprite = self.player.left
        if pressedKeys[pygame.K_UP] or pressedKeys[pygame.K_w]:
            self.player.y -= self.player.speed
            self.player.sprite = self.player.up
        if pressedKeys[pygame.K_DOWN] or pressedKeys[pygame.K_s]:
            self.player.y += self.player.speed
            self.player.sprite = self.player.down

#Village gameplay, building haus
class Village:
    def __init__(self, display, gameStateManager):
        self.font1 = pygame.font.SysFont("comicsansms", 28)
        self.display = display
        self.gameStateManager = gameStateManager
        self.player = Player(self.display, 0, 0, 10)

        global font
        font = pygame.font.SysFont("helveticams", 28)

        self.wood_score = font.render("Wood: " + str(0) + " Stone: " + str(0), True, (0,0,0))
        self.bg = pygame.image.load("graphics/villagebg.png")
        self.bg = pygame.transform.scale(self.bg, ((self.bg.get_width() * sprite_multiplier), (self.bg.get_height() * sprite_multiplier)))


    def run(self):
        self.display.fill((92, 182, 138))
        self.display.blit(self.bg, (0, 0))

        self.player.draw()

        for rock in self.rockList:
            rock.draw()
        for tree in self.treeList:
            tree.draw()

        if pygame.mouse.get_pressed()[0]:
            for tree in self.treeList:
                if tree.hitbox.collidepoint(pygame.mouse.get_pos()):
                    self.treeList.remove(tree)
                    game.WOOD += 1
            for rock in self.rockList:
                if rock.hitbox.collidepoint(pygame.mouse.get_pos()):
                    self.rockList.remove(rock)
                    game.STONE += 1

        self.wood_score = font.render(("Wood: " + str(game.WOOD) + " Stone: " + str(game.STONE)), True, (0,0,0))
        self.display.blit(self.wood_score, (100, 100))

        pressedKeys = pygame.key.get_pressed()
        if pressedKeys[pygame.K_RIGHT] or pressedKeys[pygame.K_d]:
            self.player.x += self.player.speed
            self.player.sprite = self.player.right
        if pressedKeys[pygame.K_LEFT] or pressedKeys[pygame.K_a]:
            self.player.x -= self.player.speed
            self.player.sprite = self.player.left
        if pressedKeys[pygame.K_UP] or pressedKeys[pygame.K_w]:
            self.player.y -= self.player.speed
            self.player.sprite = self.player.up
        if pressedKeys[pygame.K_DOWN] or pressedKeys[pygame.K_s]:
            self.player.y += self.player.speed
            self.player.sprite = self.player.down

#Start Screen/character chooser
class Start:
    def __init__(self, screen,gameStateManager):
        self.display = screen
        self.gameStateManager = gameStateManager
        self.play_button = pygame.image.load('graphics/play_button.png')
        self.play_button_down = pygame.image.load('graphics/play_button_down.png')

    def run(self):
        self.display.fill('red')
        current_image = self.play_button
        current_image = pygame.transform.scale(current_image, (self.play_button.get_width() * 15, self.play_button.get_height() * 10))
        button_rect = pygame.Rect(SCREEN_WIDTH/2 - current_image.get_width()/2, SCREEN_HEIGHT/2 - current_image.get_height()/2, current_image.get_width(), current_image.get_height())
        if pygame.mouse.get_pressed()[0] and button_rect.collidepoint(pygame.mouse.get_pos()):
            self.gameStateManager.set_state('open_world')
        self.display.blit(current_image, (SCREEN_WIDTH/2 - current_image.get_width()/2, SCREEN_HEIGHT/2 - current_image.get_height()/2))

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