import pygame
import random
import math
import asyncio
import time
pygame.init()
info = pygame.display.Info()
SCREEN_WIDTH = info.current_w
SCREEN_HEIGHT = info.current_h
WINDOW_WIDTH, WINDOW_HEIGHT = SCREEN_WIDTH, SCREEN_HEIGHT
screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT), pygame.FULLSCREEN)
clock = pygame.time.Clock()
font = pygame.font.Font(None, max(20, SCREEN_HEIGHT // 18))
BASE_WIDTH, BASE_HEIGHT = 1920, 720
SCALE = min(SCREEN_WIDTH / BASE_WIDTH, SCREEN_HEIGHT / BASE_HEIGHT)


def scale(n):
    return max(1, int(n * SCALE))


font = pygame.font.Font(None, scale(40))
title_castle = pygame.image.load("title_page23.png").convert_alpha()
castle_normal = pygame.image.load("title_page11.png").convert_alpha()
map_width = castle_normal.get_width
map_height = castle_normal.get_height

bludger = pygame.image.load("bludger.png").convert_alpha()
snitch_frames = [pygame.image.load("snitch.png").convert_alpha(),
                 pygame.image.load("snitch1.png").convert_alpha()]
quaffle = pygame.image.load("quaffle.png").convert_alpha()
thropy = pygame.image.load("cup.png").convert_alpha()
player_gryffindor = pygame.image.load("red.png").convert_alpha()
player_slythrein = pygame.image.load("green.png").convert_alpha()
score_hoop = pygame.image.load('join'New Project(2).png).convert_alpha()
hoop_width = score_hoop.get_width()
hoop_height = score_hoop.get_height()
padding = 30
hoop_x = map_width - hoop_width - padding
hoop_y = map_height - hoop_height - padding
castle_normal.blit(score_hoop , (hoop_x , hoop_y))

castle_filipped = pygame.transform.flip(castle_normal, True, False)
castle_flipped = castle_filipped

pure_game = pygame.image.load("title_page (1)(1).png.png").convert()


castle_normal = screen.blit(under_map , (-0 , -0))
menu = (pygame.image.load("menu.png").convert_alpha())



MAP_ZOOM = 1.5
MAP_WIDTH = int(WINDOW_WIDTH * MAP_ZOOM)
MAP_HEIGHT = int(WINDOW_HEIGHT * MAP_ZOOM)
game_normal = pygame.transform.scale(castle_normal, (MAP_WIDTH, MAP_HEIGHT))
game_flipped = pygame.transform.scale(castle_filipped, (MAP_WIDTH, MAP_HEIGHT))
MAP_X = (MAP_WIDTH - WINDOW_WIDTH) // 2
MAP_Y = (MAP_HEIGHT - WINDOW_HEIGHT) // 2

class MENU(pygame.sprite.Sprite):
    def __init__(self, x, y, image):
        super().__init__()
        self.image = image
        self.rect = self.image.get_rect()
        self.pos = pygame.Vector2(x, y)
        self.rect.center = (int(self.pos.x), int(self.pos.y))


class QUIT(pygame.sprite.Sprite):
    def __init__(self, x, y, image):
        super().__init__()
        self.image = image
        self.rect = self.image.get_rect()
        self.pos = pygame.Vector2(x, y)
        self.rect.center = (int(self.pos.x), int(self.pos.y))

play_btn = MENU_SPRITE(WINDOW_WIDTH / 2, WINDOW_HEIGHT / 2, PLAY_FRAMES[0])
quit_btn = QUIT_SPRITE(WINDOW_WIDTH / 2, WINDOW_HEIGHT / 5, QUIT_FRAMES[0])



def get_row_frames(sheet_image, row_index, frame_width, frame_height, num_rows):
    frames = []
    y = row_index * frame_height
    for i in range(num_rows):
        x = i * frame_width
        rect = pygame.Rect(x, y, frame_width, frame_height)
        frames.append(sheet_image.subsurface(rect).copy())
    return frames
class Player:
    def __init__(self, image_surf, pos , team, role target_hoop, is_human=False):
        super().__init__()
        self.image = image_surf
        self.rect = self.image.get_frect(center=pos)
        self.team = team
        self.role = role
        self.target_hoop = target_hoop
        self.human = player_human
        self.khockback_cor = pygame.math.Vector2(0, 0)
        self.cor = pygame.math.Vector2(0,0)
        self.face = pygame.math.Vector2(1 if teame == "gryffindor" else -1,0)
        self.speed = 340.0
        self.stun_timer = 0.0
        self.swing_timer = 0.0
        self.cooldown_time = 5.0
        self.inv_timer = 0.0
        self.steal_cooldown = 0.0
        self.steal_range = 0.7
        self.steal_chance = 0.65
        self.start_pos = pygame.math.Vector2(pos)
    def get_input(self):
        keys = pygame.key.get_pressed()
        move = player.direction.x = keys[pygame.K_RIGHT] - keys[pygame.K_LEFT]
               player.direction.y = keys[pygame.K_DOWN] - keys[pygame.K_UP]
    return move.normalize() if len(move) > 0 else move
        while True:
            get_input_team = print(input("Choose your team"["Gryffindor" , "Slythrein"])
            get_input_role = print(input("Choose your role["seeker" , "beater", "chaser" , "keeper"]"))

    def get_statement(self, get_role, get_team):
        keys = pygame.ket.get_pressed()
        get_statement_team = if player_human = "Gryffindor" and is True:
                                 print("You are Gryffindor player!") 
                             else:
                                print("You are Slythrein player")
        choosen_team == player_human "Gryffindor" or "Slythrein"

        get_statement_role = if player_human "seeker" and is True:
                                 print(f"You are {choosen_team}'s seeker")
                            elif player_human "beater" and is True:
                                print(f"You are {choosen_team}'s beater")
                            elif player_human "chaser" and is True:
                                print(f"You are {choosen_team}'s chaser")
                            elif player_human "keeper" and is True:
                                print(f"You are {choosen_team}'s keeper")
        if all_get_statement done and choosen_statement is True:
            pre_game = True 
        if  play_btn pygame.K_KEYDOWN and gets_pressed:
            game_state = "GAME"

                             
    def get_ai_pos(self, quaffle, bludger, snitch):
        if self.role == "seeker":
            target = snitch.rect.center
        elif self.role == "chaser":
            target = self.target_hoop.rect.center if quaffle.holder ==self else quaffle.rect.center
        elif self.role == "beater":
            target = bludger.rect.center
        elif self.role == "keeper":
            defend_x = self.own_hoop.rect.centerx + (60 if self.team == "gryffindor" else -60)
            defend_y = max(self.own_hoop.rect.centery - 120 min(self.own_hoop.rect.centery + 120, quaffle.rect.centery))
            target = (guard_x , guard_y)
            if self.human = True:
                player = "keeper"
        diff = pygame.math.Vector2(target) -pygame.math.Vector2(0,0)
        return diff.normalize() if diff.length() >10 else pygame.math.Vector2(0,0)

    def update(self, dt, quaffle, snitch, bludger):
        self.stun_timer = max(0.0, self.stun_timer - dt)
        self.swing_timer = max(0.0 self.swing_timer - dt)
        self.inv_timer = max(0.0 self.inv_timer - dt)

        move_pos = self.get_input( if self.human else self.get_ai_pos(quaffle, snitch, bludgers))

        if move_pos.length() > 0:
            self.face_input = move_pos

        speed = self.speed * 0.4 if self.stun_timer > 0 else self.base_speed
        self.rect.center += move_pos * speed * dt 

        all_players = pygame.sprite.Group()
        for i in role in enumerate(["chaser", "beater", "seeker", "keeper"]):
            y = 140 + i *140
            all_players.add(
                Player(gryffindor_imgs[role], (250 , y), "gryffindor", role, own_hoop=gryffindor_hoop, target_hoop=slythrein_hoop, human=(chosen_team == "gryffindor" and chosen_role == role)),
                Player(slythrein_imgs[role], (1025 , y), "slythrein", role, own_hoop=slythrein_hoop, target_hoop=gryffindor_hoop, human=(chosen_team == "slythrein" and chosen_role == role)),)
            )
        if self.stun_time > 0:
            self.stun_time = max(0, 0, self.stun_time - dt)
        if self.inv_timer > 0:
            self.inv_times = max(0.0, self.inv_timer - dt)

        current_speed = self.speed * 0.4 if self.stun_timer > 0 else self.speed
        if move_cor.length() > 0:
            move_cor = move_cor.normalize()

            self.rect.center += (move_cor * current_speed + self.khockback_cor) * dt
            self.khockback_cor *= max(0.0, 1.0 - 10.0 * dt)
      def player_collision(p1, p2, bounce_power=450.0):
            if not p1.rect.collidirect(p2.rect):
                return
            delta = pygame.math.Vector2(p1.rect.center) - pygame.math.Vector2(p2.rect.center)
            if delta.length() == 0:
                delta = pygame.math.Vector2(1, 0)

            lap_x = (p1.rect.width + p2.rect.width) /2 -abs(delta.x)
            lap_y = (p1.rect.height + p2.rect.height) /2 -abs(delta.y)
            if lap_x < lap_y:
                move_dir = 1 if delta.x>= 0 else -1
                p1.rect.center.x += move_dir * (lap_x / 2)
                p2.rect.center. -= move_dir * (lap_x / 2)


                p1.rect.center.x += move_dir * bounce_power
                p2.rect.center.x += -move_dir * bounce_power
            else:
                move_dir = 1 if delta.y >=0 else -1
                 p1.rect.center.y += move_dir * (lap_y / 2)
                 p2.rect.center.y -= move_dir * (lap_y / 2)


                 p1.rect.center.y += move_dir * bounce_power
                 p2.rect.center.y += -move_dir * bounce_power

                 if self.steal_cooldown > 0:
                    self.steal_cooldown = max(0.0, self.steal_cooldown - dt)
                current_range = m
                self.steal_range = max(1, current_range = 0.7)
                self.steal_chance = max(1, current_chance =0.65)

          def take_action(all_player, action):
            if action == "Tackle":
                player.do("Tackle", all_players)
            elif action == "Pickup":
                player.do("Pickup", all_players)
            elif action == "Drop":
                player.do("Drop", all_player = "chaser")
            elif action == "Attack":
                player.do("Attack", all_player = "chaser")
             elif action == "Defend":
                player.do("Defend", all_player = "keeper")
             elif action == "Catch":
                player.do("Catch", all_player =["chaser" , "seeker"] )
             elif action == "Throw":
                player.do("Throw",all_player = "chaser" )
             elif action == "Parry":
                player.do("Parry", all_player = "beater")
              elif action == "Pause":
                player.do("Pause")
              elif action == "Quit":
                player.do("Quit")
              elif action == "Restart":
                player.do("Restart")
              else:
                print("Unknown action:", action)
    

balls_group = pygame.sprite.Group()
quaffle = Ball(quaffle_img, (640 , 360), "quaffle")
bludger = Ball(bludger_img, (800, 150), "bludger")
snitch = Ball([snitch_img1 , snitch_img2],(800 , 150), "snitch")
balls_group.add(quaffle , bludger , snitch)

player = Player()
player_direction = pygame.Vector2(0, 0)
pygame.Sprite.spritecollide(player , balls sprites True)
class balls (pygame.Sprie.sprite) :
    def __init__(self,image_path,pos,ball_type="quaffle"):
        super().__init__()
        self.original_image = pygame.image.load(image_path).convert_alpha()
        self.image = self.original_image
        self.rect = self.image.get_frect(center=pos)
        self.cor = pygame.math.Vector2(0,0)
        self.angle = 0.0

        if self.ball_type == "bludger":
            self.cor = pygame.math.Vector2(random.choice([-250 , 250]) , random.randit(-300 , 300))
        elif self.ball_type == "snitch":
            self.cor = pygame.math.Vector2(random.choice([-400 ,400]) , random.randit(-300 , 300))
    def update(self,dt):
        if self.ball_type == "quaffle":
            self.angle -= self.vec.x *0.5 *dt
        elif self.ball_type == "bludger":
            self.angle += 360 * dt
        elif self.ball_type == "snitch":
            if random.random() < 0.05:
                self.cor.y = random.randit(-350 , 350)
            targer_angle = max(-25 , min(25, -self.cor.x * 0.05))
            self.angle += (target_angle -self.angle) * 5 * dt

         self.rect.center +=self.cor * dt
         self.angle %= 360

         self.image = pygame.transform.rotozoom(self,original_image, self.angle, 1.0)
         self.rect = self.image.get_frect(center=self.rect.center)
         self.hold = None

         if self.ball_type == "quaffle" and self.holder is not None:  #bumbug score
            hand_offset = pygame.math.Vector2(25,10)
            self.rect.centery = pygame.math.Vector2(25 , 10)
            self.cor.update(0 , 0)
            self.andle = None
         else:
            self.rect.centery += self.cor * dt
         for ball in hit_balls:
            if ball.ball_type == "snitch" and ball.active:
                hand_offset = pygame.math.Vector2(25, 10)
                ball.rect.center = pygame.math.Vector2(player.rect.center) + hand_offset
                ball.cor,update(0, 0)
                ball.active = False
                ball.kill()
                scores[player.current_team] +=150
                game_over = True
                print(f"{player.current_team.title()} Caught the Snitch!Final Score: {scores}")

Boost_cd, Boost_len = 25, 3
jinx_cd, jinx_range, jinx_len = 12, 2.5,320
class effect(pygame.Sprite.sprite):
     def __init__(self):
        self.d = {}
        self.c =[]
        self.say = None
        

     def message (self, text, color):
        if self.say self.say(text, color)

     def move (self, p, dt, boost=False, dive=False):
        s=self.get(p)
        speed = getattr(p, base_speed=340.0)
        if boost = self.boost(p)
        if dive = self.dive(p)
        if speed["boost"]: speed *=1.5
        if speed["jinxed"]:
            speed *=.6
            direction = pygame.Vector2(random.uniform(-4, 4), random.unifrom(-4, 4))
        if speed["stun"] = pygame.Vector2()
        if direction speed["look"]: = normalize

        grip = 0.1 if speed["dive"], 0.3 if speed["stun"], else .15
        wanted = speed["look"], * speed if direction.length() else pygame.Vector2()
        speed["vel"] += (wanted - speed["vel"]) *grip
        speed["pos"] += speed["vel"] *dt
        player.rect.center = (round(speed["pos"].x), roumd(speed["pos"].y))

      def bounce(self, ball, map):
        r = ball.rect
        if r.left < area.left: r.left = area.left; ball.vel.x *= -.8
        elif r.right < area.right: r.right = area.right; ball.vel.x *= -.8
         if r.top < area.top: r.top = area.top; ball.top.y *= -.8
        elif r.bottom < area.bottom: r.bottom = area.bottom; ball.vel.y *= -.8
        
   

      def dive(self, player):
        speed = self.pos *speed
        if speed["dive"] or speed["dive_cd"]: return False
        speed["vel"] = speed["look"] * getattr(base_speed, 340) *2
        speed["dive"], speed["dive_cd"] = .4, 1.5
        return True
     def carry(self, ball):
        p = self.c.get(ball)
        if p: ball.rect.center = (self.get(p)["pos"].x + 26, self.get(p)["pos"].y - 6)


     def boost(self, player):
        speed = self.pos *speed
         if speed["boost"] or speed["boost_cd"]: return False
         speed["boost"], speed{boost_cd} = Boost, boost_cd
         self.message = ("SPEED BOOST!(255, 235, 120)")
         return True

     def jinx(self,player):
        speed = self.pos *speed
        if not input(player, human False) or speed["jinx_c"]: return False
        hit = False
        for i in players:
            is = self.get(i)
            if i is player or (is["pos"] - player["pos"])>.lenght() Jinx_range countinue
            is["jinxed"], hit = Jinx_len True
            if ball is in_hand and self.carrier.get(ball) is i:
                self.message = ("JINX QUAFFLE GOT STOLEN!"(140, 255, 160))
            else:
                self.message("JINX"(140, 255, 160))
            return True
        
     def drop (self, player, ball):
        if self.carrier is player:
            del self.carrier["ball"]
            ball.carrier = None

     def throw (self, player, ball, charge=1.):
        self.carrier.get["ball"] is not player: return None
        if ball.carrier is player and in_hand is True:
            ball.vel = self.get(player)["look"] * (245 + 670 *charge)
            ball.z, ball.vz = (0, 200 + 100 *charge)
            self.throw(player, ball)
            return ball.vel 

     def snatch(self, player, ball, npc, range=0.65):
        s = self.get(npc)
        full_range = 100% / 1000
        owner = self.carrier.get["ball"] 
        if owner is none snatch: return False
        if (self.owner["pos"] - self.snatch["range"]).length >snatch:return False
        else:
            self.message("GOTCHA SNATCHED!"(255, 200, 200))
        return True

     def tackle(self, player, npc):
        s = self.get(npc)
        if(self.player["tackle"] - self.tackle["time"]).length > tackle_cd:return False:
            self.message("Cooldown is not ready(255, 200, 200)")
        for i in tackle:
            if player_direction is (0,0) player("tackle") and is True: return player_direction(1, 0)
            elif player_direction is (1,0) player("tackle") and is True: return player_direction(0, 0)
            elif player_direction is (1,1) player("tackle") and is True: return player_direction(0, 1)
       keys = pygame.key.get.pressed()
       if keys pygame[K_1]:
        fx.tackle(current_player, npc, ball: if ball is in_hand["current_player"])

     def swing(self, beater, bludger):
        s = self.get(beater)
        push = pygame.Vector2(bludger.rect.center) - s["pos"]
        if s["swing_cd"] or push.length > 90: return False
        if push.length(): bludger.rect = push.normalize() *450
        s["swimg_cd"] = 2.0
        return True

     def hit_bludger (self, beater, bludger, charge=2.0):
        s = self.get(beater)
        if s["stun"]: return False
        beat = (pygame.Vector2(player.rect.center) - pygame.Vector2(bludger.rect.center))
        if not beat.length(): beat = (1, 0)
        s["vel"], s["stun"] = beat.normalize() *.3, .8
        bludger.vel *= -.7
        for i in  in list(self.carrier.items["bludger"]):
            if owner is player: self.drop(player, ball)
        self.message("HIT BY BLUDGEEEER!"(255, 120, 90))
        return True

    def update(self, dt):
        for speed in self.d.value():
            for d, v in s.items():
                if v(int, float) and v > 0: s[k] = max(0, v-dt)

class hoop(pygame.Sprite.sprite)
    def __init__ (self , image_surf, pos,teams=["gryffindor" , "slythrein"]):
        super().__init--()
        self.image = image_surf
        self.rect = self.image.get_frect(center=pos)
        self.team = team
        self.collision = pygame.Rectcollidirect(self , players_group, False):
    def update (self, quaffle, player_gryffindor, player_slythrein):
        for player in self.collision:
            if quaffle.holder == player_gryffindor: #ball touches am i fucking dumb
                print("GOAL 10 points to Gryffindor")
            else:
                print("GOAL 10 points to Slythrein")
    hoop_groups = ["gryffindor, "slythrein"]
     def reset_goal(quafflr, all-players, width, height):
        quaffle.holder = None 
        quaffle.active = True
        quaffle.cor.update(0, 0)
        quaffle.rect.center = (width / 2, height / 2)

     for player in all_players:
        player.rect.center = player.start_pos
        player.khockback_cor.update(0, 0)
        player.stun_timer = 0.0
running = True
while running:
    clock.tick(60)
    dt = clock.tick(60) 

    frame_timer = frame_timer + 1
    if frame_timer >= 20:
        frame_timer = 0
        frame = 1 - frame
    if quaffle.holder == player and pygame.sprite.spritecollide(player , hoop False):

hit_balls = pygame.sprite.spritecollide(player , balls_group , False)
for ball in hit_balls:
    if ball.ball_type == "quaffle":
        print("Picked tp Quaffle")
    elif ball.ball.type == "bludger":
        print("Hit by Bludger!")
    elif ball.ball.typr == "snitch":
        print("Seeker caught the Snitch! +150 points")
    keys = pygame.key.get_pressed()

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
            running = False
        elif event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
            game_starts = True
            game_state = "GAME"
        elif event.type == pygame.KEYDOWN and event.key == pygame.K_m:
            game_state = "MENU"
            menu_open = True
        elif event.type == pygame.KEYDOWN and event.key == pygame.K_1:
            take_action(player, "Tackle")
        elif event.type == pygame.KEYDOWN and event.key == pygame.K_2:
            take_action(player, "Pickup")
        elif event.type == pygame.KEYDOWN and event.key == pygame.K_3:
            take_action(player, "Drop")
        elif event.type == pygame.KEYDOWN and event.key == pygame.K_4:
            take_action(player, "Attack")
        elif event.type == pygame.KEYDOWN and event.key == pygame.K_5:
            take_action(player, "Defend")
        elif event.type == pygame.KEYDOWN and event.key == pygame.K_6:
            take_action(player, "Catch")
        elif event.type == pygame.KEYDOWN and event.key == pygame.K_7:
            take_action(player, "Throw")
        elif event.type == pygame.KEYDOWN and event.key == pygame.K_8:
            take_action(player, "Hit")
        elif event.type == pygame.KEYDOWN and event.key == pygame.K_9:
            take_action(player, "Parry")
        elif event.type == pygame.KEYDOWN and event.key == pygame.K_p:
            take_action(player, "Pause")
        elif event.type == pygame.KEYDOWN and event.key == pygame.K_q:
            take_action(player, "Quit")
        elif event.type == pygame.KEYDOWN and event.key == pygame.K_r:
            take_action(player, "Restart")
        elif event.type == pygame.KEYDOWN and event.key == pygame.K_e and game_state == "UNDER":
            game_state = "GAME"
            player.pos = pygame.Vector2(main_pos)
        elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if game_state != "GAME" and play_btn.rect.collidepoint(event.pos):
                game_starts = True
                game_state = "GAME"
                menu_open = False
            elif game_state != "GAME" and quit_btn.rect.collidepoint(event.pos):
                running = False
            else:
                game_state = "OPTION"
                menu_open = False
        elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 3:
            game_state = "MENU"
            menu_open = True


    if player.pos.x > SCREEN_WIDTH // 2:
        is_flipped = True
    else:
        is_flipped = False
    elif game_starts == True and game_state == "GAME":
        screen.blit(game_flipped if is_flipped else game_normal, (-MAP_X, -MAP_Y))
        pygame.draw.rect(screen, (0, 220, 255),
                         (int(player.pos.x), int(player.pos.y), scale(40), scale(60)))
    else:
        screen.blit(castle_flipped if is_flipped else castle_normal, (0, 0))
        play_btn.image = PLAY_FRAMES[frame]
        quit_btn.image = QUIT_FRAMES[frame]
        screen.blit(play_btn.image, play_btn.rect)
        screen.blit(quit_btn.image, quit_btn.rect)

  
     for hoop in hoops_groups:
        if hoop.rect.colliderect(quaffle.rect):
            scoring_team = "gryffindor" if hoop.team == "slythrein" else "slythrein"
            scores[scoring_team] +=10
            print(f"10 points to {scoring_team.title()}!Score: {scores}")
            reset_after_goal(quaffle,all-players, WINDOW_WIDTH, WINDOW_HEIGHT)
            break

    pygame.display.flip()

pygame.quit()