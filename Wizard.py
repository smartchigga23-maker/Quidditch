import pygame 
import random 
import math
import json
import asynico
import sys 
import time
pygame.init()
SCREEN_WIDTH = 1920
SCREEN_HEIGHT = 720
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
clock = pygame.time.Clock()

raw_castle = pygame.image.load("title_page23.png").convert()
castle_normal = pygame.transform.scale(raw_castle, (SCREEN_WIDTH, SCREEN_HEIGHT))
castle_flipped = pygame.transform.flip(castle_normal, True, False)

raw_game = pygame.image.load("title_page (1)(1).png").convert()
game_normal = pygame.transform.scale(raw_game, (SCREEN_WIDTH, SCREEN_HEIGHT))
game_flipped = pygame.transform.flip(game_normal, True, False)

sprite_sheet = pygame.image.load("menu-1.png").convert_alpha()
sheet = sprite_sheet



event.type_0==pygame.KEYDOWN and event.key==pygame.K_SPACE:
player.direction.x=int(keys[pygame.K_RIGHT])-int(keys[pygame.K_LEFT])
player.direction.y=int(keys[pygame.K_DOWN])-int(keys[pygame.K_UP])
event.type_1==pygame.custom_event("K_1") and event.key==pygame.K_SPACE:
event.type_1=self_Tackle
event.type_2==pygame.K_2:
event.type_2=self_Pickup
event.type_3==pygame.K_3:
event.type_3=self_Drop
event.type_4==pygame.K_4:
event.type_4=self_Attack
event.type_5==pygame.K_5:
event.type_5=self_Defend
event.type_6==pygame.K_6:
event.type_6=self_Catch
event.type_7==pygame.K_7:
event.type_7=self_Throw
event.type_8==pygame.K_8:
event.type_8=self_Hit
event.type_9==pygame.K_p":
event.type_9=self_Pause
event.type_10==pygame.K_q:
event.type_10=self_Quit
event.type_11==pygame.K_r:
event.type_11=self_Restart

elif event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1:
                game_state = "OPTION"
            elif event.button == 2:
                game_state = "MENU"
            elif event.button == 3:
                game_state = "QUIT"
player_direction = pygame.math.Vector2(0, 0)
game_state = "MENU"
menu_open=False
is_flipped = False 
sprite_sheet=pygame.image.load("menu-1.png").convert_alpha()

def get_item(col, scale=3):
    rect = pygame.Rect(col * 42, 0, 42, 16)
    img = sheet.subsurface(rect)
    return pygame.transform.scale_by(img, scale)

PLAY = [get_item(4),get_item(5)]
OPTION= [get_item(6),get_item(7)]
MENU = [get_item(8),get_item(9)]
QUIT = [get_item(12),get_item(13)]
class MENU(pygame.sprite.Sprite):
    def __init__(self, x, y, image,pos):
        super().__init__()
        self.image = pygame.image.load('join',title_page23.png').convert_alpha()
        self.rect = self.image.get_rect(topleft=(x, y))
        self.pos = self.rect.get_center.Vector2(WINDOW_WIDTH / 2, WINDOW_HEIGHT / 2)
pygame.image.load('join',title_page23.png').convert_alpha()
    def __init__(self, x, y, image,pos):
        super().__init__()
        self.image = pygame.image.load('join',title_page23.png').convert_alpha()
        self.rect = self.image.get_rect(topleft=(x, y))
        self.pos = self.rect.get_center.Vector2(WINDOW_WIDTH / 2, WINDOW_HEIGHT / 4)
class QUIT(pygame.sprite.Sprite):
    def __init__(self, x, y, image,pos):
        super().__init__()
        self.image = pygame.image.load('join',title_page23.png').convert_alpha()
        self.rect = self.image.get_rect(topleft=(x, y))
        self.pos = self.rect.get_center.Vector2(WINDOW_WIDTH / 2, WINDOW_HEIGHT / 5)

if custom.key == pygame.K__SPACE:
    game_state="MENU"
if pressed_key == pygame.K_SPACE:
    game_state="{"PLAY": PLAY, "OPTION": OPTION, "MENU": MENU, "QUIT": QUIT}  

if pressed_key ==pygame.custom.mouse.get_pressed()[0]:
    game_state="OPTION"
if pressed_key ==pygame.custom.mouse.get_pressed()[1]:
    game_state="MENU"
if pressed_key ==pygame.custom.mouse.get_pressed()[2]:
    game_state="QUIT"
if game_starts==True:
    game_state="GAME"



def get_row_frames(sheet, row_index, frame_width, frame_height, num_columns):
    frames = []
    y = row_index * frame_height  
    
    for col in range(num_columns):
        x = col * frame_width   
        rect = pygame.Rect(x, y, frame_width, frame_height)
        frames.append(sheet.subsurface(rect))
        
    return frames


sprite_sheet2 = pygame.image.load("mana-1.png").convert_alpha()
animations_1 = {
    "Mana":   get_row_frames(sprite_sheet2, row_index=3, frame_width=64, frame_height=64, num_rows=8),
    "Health": get_row_frames(sprite_sheet2, row_index=0, frame_width=64, frame_height=64, num_rows=8),
    "Stamina": get_row_frames(sprite_sheet2, row_index=2, frame_width=64, frame_height=64, num_rows=8),
}

if custom.key == pygame.K__SPACE:
    game_state="MENU"
if pressed_key == pygame.K_SPACE:
    game_state="START"
if game_starts==True:
    game_state="GAME"


is_flipped = True

def take_action(self, action):
    if action == "Tackle":
        self.Tackle()
    elif action == "Pickup":
        self.Pickup()
    elif action == "Drop":
        self.Drop()
    elif action == "Attack":
        self.Attack()
    elif action == "Defend":
        self.Defend()
    elif action == "Catch":
        self.Catch()
    elif action == "Throw":
        self.Throw()
    elif action == "Hit":
        self.Hit()
    elif action == "Pause":
        self.Pause()
    elif action == "Quit":
        self.Quit()
    elif action == "Restart":
        self.Restart()

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                player.direction.x = int(keys[pygame.K_RIGHT]) - int(keys[pygame.K_LEFT])
                player.direction.y = int(keys[pygame.K_DOWN]) - int(keys[pygame.K_UP])
            elif event.key == pygame.K_1:
                take_action("Tackle")
            elif event.key == pygame.K_2:
                take_action("Pickup")
            elif event.key == pygame.K_3:
                take_action("Drop")
            elif event.key == pygame.K_4:
                take_action("Attack")
            elif event.key == pygame.K_5:
                take_action("Defend")
            elif event.key == pygame.K_6:
                take_action("Catch")
            elif event.key == pygame.K_7:
                take_action("Throw")
            elif event.key == pygame.K_8:
                take_action("Hit")
            elif event.key == pygame.K_p:
                take_action("Pause")
            elif event.key == pygame.K_q:
                take_action("Quit")
            elif event.key == pygame.K_r:
                take_action("Restart")
class menu(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = pygame.image.load("")
