import pygame
import random
import math
import sys
import time
pygame.init()
info = pygame.display.Info()
SCREEN_WIDTH = info.current_w
SCREEN_HEIGHT = info.current_h
WINDOW_WIDTH, WINDOW_HEIGHT = SCREEN_WIDTH, SCREEN_HEIGHT
screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT), pygame.FULLSCREEN)
clock = pygame.time.Clock()
BASE_WIDTH, BASE_HEIGHT = 1920, 720
SCALE = min(SCREEN_WIDTH / BASE_WIDTH, SCREEN_HEIGHT / BASE_HEIGHT)


def scale(n):
    return max(1, int(n * SCALE))


font = pygame.font.Font(None, scale(40))
small_font = pygame.font.Font(None, scale(26))


title_castle = pygame.image.load("title_page23.png").convert_alpha()
castle_normal = pygame.image.load("title_page (1)(1).png.png").convert_alpha()
under_map = pygame.image.load("undermap.png").convert_alpha()
under_map_W = under_map.get_width()
under_map_H = under_map.get_height()

bludger_img = pygame.image.load("bludger.png").convert_alpha()
snitch_frames = [pygame.image.load("snitch.png").convert_alpha(),
                 pygame.image.load("snitch1.png").convert_alpha()]
quaffle_img = pygame.image.load("quaffle.png").convert_alpha()
thropy = pygame.image.load("cup.png").convert_alpha()
player_gryffindor = pygame.image.load("red.png").convert_alpha()
player_slythrein = pygame.image.load("green.png").convert_alpha()

castle_filipped = pygame.transform.flip(castle_normal, True, False)
castle_flipped = castle_filipped

pure_game = pygame.image.load("title_page (1)(1).png.png").convert_alpha()

try:
    menu_img = pygame.image.load("menu.png").convert_alpha()
except (pygame.error, FileNotFoundError, OSError):
    print("menu.png not found - using title_page23.png for the start screen")
    menu_img = pygame.image.load("title_page23.png").convert_alpha()

menu_scale = max(WINDOW_WIDTH / menu_img.get_width(), WINDOW_HEIGHT / menu_img.get_height())
menu_screen = pygame.transform.smoothscale(
    menu_img,
    (int(menu_img.get_width() * menu_scale), int(menu_img.get_height() * menu_scale)))
menu_rect = menu_screen.get_rect(center=(WINDOW_WIDTH // 2, WINDOW_HEIGHT // 2))

MAP_ZOOM = 1.5
MAP_WIDTH = int(WINDOW_WIDTH * MAP_ZOOM)
MAP_HEIGHT = int(WINDOW_HEIGHT * MAP_ZOOM)
MAP_X = (MAP_WIDTH - WINDOW_WIDTH) // 2
MAP_Y = (MAP_HEIGHT - WINDOW_HEIGHT) // 2
MAP_SCALE = MAP_WIDTH / castle_normal.get_width()

game_normal = pygame.transform.scale(castle_normal, (MAP_WIDTH, MAP_HEIGHT))
game_flipped = pygame.transform.flip(game_normal, True, False)

UNDER_TIME = 30.0
under_x = 0
under_y = 0
under_trigger = random.uniform(30.0, 120.0)
under_active = False
under_time_left = 0.0
under_speed = scale(8)
main_pos = pygame.Vector2(0, 0)
play_time = 0.0

game_state = "MENU"
is_flipped = False
menu_open = False
game_starts = False
paused = False
frame = 0
frame_timer = 0
running = True
mouse_pos = (0, 0)

game_over = False
winner = ""
MATCH_POINTS = 300
scores = {"gryffindor": 0, "slythrein": 0}

CHOSEN_TEAM = "gryffindor"
CHOSEN_ROLE = "chaser"

messages = []


class message(pygame.sprite.Sprite):
    def __init__(self, text, color=(255, 240, 180), lifetime=2.0, message_font=None):
        super().__init__()
        self.text = text
        self.color = color
        self.lifetime = lifetime
        self.max_life = lifetime
        self.image = message_font.render(text, True, color)
        self.rect = self.image.get_rect()
        self.alive = True

    def update(self, dt):
        self.lifetime = self.lifetime - dt
        if self.lifetime <= 0:
            self.alive = False
            self.kill()

    def draw(self, surf, x, y):
        img = self.image
        if self.lifetime < 0.7:
            img = self.image.copy()
            img.set_alpha(int(255 * (self.lifetime / 0.7)))
        surf.blit(img, (x, y))


def add_message(text, color=(255, 240, 180)):
    messages.append(message(text, color, 2.0, small_font))
    if len(messages) > 6:
        messages.pop(0)


def update_messages(dt):
    for m in messages:
        m.update(dt)
    messages[:] = [m for m in messages if m.alive]


def draw_messages(surf):
    y = 110
    for m in messages:
        m.draw(surf, surf.get_width() - m.image.get_width() - 20, y)
        y = y + m.image.get_height() + 8


def draw_score(surf, scores, match_seconds):
    gryffindor_score = scores.get("gryffindor", 0)
    slytherin_score = scores.get("slythrein", 0)

    gryffindor_text = small_font.render("Gryffindor: " + str(gryffindor_score), True, (255, 60, 60))

    slytherin_text = small_font.render("Slytherin: " + str(slytherin_score), True, (60, 255, 60))

    total_seconds = int(match_seconds)
    minutes = total_seconds // 60
    seconds = total_seconds % 60
    if seconds < 10:
        seconds_string = "0" + str(seconds)
    else:
        seconds_string = str(seconds)
    clock_string = str(minutes) + ":" + seconds_string
    clock_text = font.render(clock_string, True, (255, 255, 255))

    screen_width = surf.get_width()
    middle = screen_width // 2
    clock_x = middle - clock_text.get_width() // 2
    clock_y = 18

    gap = clock_text.get_width() // 2 + 20
    gryffindor_x = middle - gap - gryffindor_text.get_width()
    gryffindor_y = 18

    slytherin_x = middle + gap
    slytherin_y = 18

    surf.blit(gryffindor_text, (gryffindor_x, gryffindor_y))
    surf.blit(clock_text, (clock_x, clock_y))
    surf.blit(slytherin_text, (slytherin_x, slytherin_y))

    if gryffindor_score > slytherin_score:
        mark_x = gryffindor_x + gryffindor_text.get_width() // 2
        mark_color = (255, 60, 60)
    elif slytherin_score > gryffindor_score:
        mark_x = slytherin_x + slytherin_text.get_width() // 2
        mark_color = (60, 255, 60)
    else:
        mark_x = 0
        mark_color = (0, 0, 0)

    if gryffindor_score != slytherin_score:
        mark_text = small_font.render("^", True, mark_color)
        mark_x = mark_x - mark_text.get_width() // 2
        mark_y = 2
        surf.blit(mark_text, (mark_x, mark_y))


class Result(pygame.sprite.Sprite):
    def __init__(self, panel_file="result.png"):
        super().__init__()
        try:
            self.image = pygame.image.load(panel_file).convert_alpha()
        except (pygame.error, FileNotFoundError, OSError):
            self.image = pygame.Surface((scale(620), scale(260)), pygame.SRCALPHA)
            pygame.draw.rect(self.image, (0, 0, 0, 210), self.image.get_rect(), border_radius=scale(24))
            pygame.draw.rect(self.image, (255, 220, 80), self.image.get_rect(), scale(4), border_radius=scale(24))
        self.rect = self.image.get_rect()
        self.lines = []

    def set_lines(self, lines, line_font, color=(255, 255, 255)):
        self.lines = [line_font.render(t, True, color) for t in lines]

    def update(self, dt=0):
        pass

    def draw(self, surf):
        panel_rect = self.image.get_rect(center=(surf.get_width() // 2, surf.get_height() // 2))
        surf.blit(self.image, panel_rect)
        total_h = 0
        for line in self.lines:
            total_h = total_h + line.get_height() + scale(8)
        y = panel_rect.centery - total_h // 2
        for line in self.lines:
            r = line.get_rect(center=(panel_rect.centerx, y + line.get_height() // 2))
            surf.blit(line, r)
            y = y + line.get_height() + scale(8)


result_panel = Result()

def get_item(col, size=3):
    img = pygame.image.load("New Project (" + str(col) + ").png").convert_alpha()
    return pygame.transform.scale_by(img, size * SCALE)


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
        self.rect = self.image.get_rect(topleft=(x, y))
        self.pos = pygame.Vector2(x, y)
        self.rect.center = (int(self.pos.x), int(self.pos.y))


MENU_SPRITE, QUIT_SPRITE = MENU, QUIT

PLAY_FRAMES = [get_item(4), get_item(5)]
OPTION_FRAMES = [get_item(6), get_item(7)]
MENU_FRAMES = [get_item(8), get_item(9)]
QUIT_FRAMES = [get_item(10), get_item(11)]
PLAY = PLAY_FRAMES
OPTION = OPTION_FRAMES

BUTTONS = {"PLAY": PLAY_FRAMES, "OPTION": OPTION_FRAMES, "MENU": MENU_FRAMES, "QUIT": QUIT_FRAMES}

play_btn = MENU_SPRITE(WINDOW_WIDTH / 2, WINDOW_HEIGHT * 0.45, PLAY_FRAMES[0])
option_btn = MENU_SPRITE(WINDOW_WIDTH / 2, WINDOW_HEIGHT * 0.58, OPTION_FRAMES[0])
menu_btn = MENU_SPRITE(WINDOW_WIDTH / 2, WINDOW_HEIGHT * 0.71, MENU_FRAMES[0])
quit_btn = QUIT_SPRITE(WINDOW_WIDTH / 2, WINDOW_HEIGHT * 0.84, QUIT_FRAMES[0])

sprite_sheet2 = pygame.image.load("menu-1.png").convert_alpha()


def get_row_frames(sheet, row_index, frame_width, frame_height, num_rows):
    frames = []
    y = row_index * frame_height
    for i in range(num_rows):
        x = i * frame_width
        rect = pygame.Rect(x, y, frame_width, frame_height)
        frames.append(sheet.subsurface(rect).copy())
    return frames


animations_1 = {
    "Mana": get_row_frames(sprite_sheet2, row_index=3, frame_width=64, frame_height=64, num_rows=8),
    "Health": get_row_frames(sprite_sheet2, row_index=0, frame_width=64, frame_height=64, num_rows=8),
    "Stamina": get_row_frames(sprite_sheet2, row_index=2, frame_width=64, frame_height=64, num_rows=8),
}

hoop_img = pygame.transform.scale_by(pygame.image.load("New Project (2).png").convert_alpha(), MAP_SCALE)


class hoop:
    def __init__(self, pos, team, image):
        self.image = image
        self.rect = self.image.get_rect(center=pos)
        self.team = team


gryffindor_hoop = hoop((int(MAP_WIDTH * 0.10), int(MAP_HEIGHT * 0.45)), "gryffindor", hoop_img)
slythrein_hoop = hoop((int(MAP_WIDTH * 0.90), int(MAP_HEIGHT * 0.45)), "slythrein", hoop_img)
hoops_groups = [gryffindor_hoop, slythrein_hoop]

game_normal.blit(gryffindor_hoop.image, gryffindor_hoop.rect.topleft)
game_normal.blit(slythrein_hoop.image, slythrein_hoop.rect.topleft)
game_flipped = pygame.transform.flip(game_normal, True, False)


class Ball:
    def __init__(self, image, pos, ball_type="quaffle"):
        if type(image) == list:
            self.frames = image
        else:
            self.frames = [image]
        self.ball_type = ball_type
        self.frame_index = 0
        self.frame_timer = 0.0
        self.aim_timer = 0.0
        self.original_image = self.frames[0]
        self.image = self.original_image
        self.rect = self.image.get_rect(center=pos)
        self.cor = pygame.math.Vector2(0, 0)
        self.angle = 0.0
        self.holder = None
        if ball_type == "bludger":
            self.cor = pygame.math.Vector2(random.choice([-250, 250]), random.randint(-300, 300))
        elif ball_type == "snitch":
            self.cor = pygame.math.Vector2(random.choice([-400, 400]), random.randint(-300, 300))

    def reset(self, pos):
        self.frame_index = 0
        self.frame_timer = 0.0
        self.aim_timer = 0.0
        self.original_image = self.frames[0]
        self.image = self.original_image
        self.rect = self.image.get_rect(center=pos)
        self.holder = None
        self.angle = 0.0
        if self.ball_type == "bludger":
            self.cor = pygame.math.Vector2(random.choice([-250, 250]), random.randint(-300, 300))
        elif self.ball_type == "snitch":
            self.cor = pygame.math.Vector2(random.choice([-400, 400]), random.randint(-300, 300))
        else:
            self.cor = pygame.math.Vector2(0, 0)

    def update(self, dt):
        if self.ball_type == "quaffle" and self.holder is not None:
            hand = pygame.math.Vector2(scale(28), scale(12))
            if self.holder.face.x < 0:
                hand.x = -hand.x
            self.rect.center = (int(self.holder.rect.centerx + hand.x),
                                int(self.holder.rect.centery + hand.y))
            self.cor.update(0, 0)
            self.angle = 0.0
            self.image = self.original_image
            return

        if self.ball_type == "quaffle":
            self.cor *= 0.99
            self.angle -= self.cor.x * 0.5 * dt
        elif self.ball_type == "bludger":
            self.angle += 360 * dt
            self.aim_timer -= dt
            if self.aim_timer <= 0:
                self.aim_timer = random.uniform(1.5, 3.5)
                self.cor = pygame.math.Vector2(random.choice([-250, 250]), random.randint(-300, 300))
        elif self.ball_type == "snitch":
            if random.random() < 0.05:
                self.cor.y = random.randint(-350, 350)
            if random.random() < 0.02:
                self.cor.x = random.choice([-400, 400])
            self.frame_timer += dt
            if self.frame_timer > 0.08:
                self.frame_timer = 0.0
                self.frame_index = (self.frame_index + 1) % len(self.frames)
                self.original_image = self.frames[self.frame_index]
            target_angle = max(-25, min(25, -self.cor.x * 0.05))
            self.angle += (target_angle - self.angle) * 5 * dt

        self.rect.center = (int(self.rect.centerx + self.cor.x * dt),
                            int(self.rect.centery + self.cor.y * dt))

        if self.rect.left < 0:
            self.rect.left = 0
            self.cor.x = abs(self.cor.x)
        if self.rect.right > MAP_WIDTH:
            self.rect.right = MAP_WIDTH
            self.cor.x = -abs(self.cor.x)
        if self.rect.top < 0:
            self.rect.top = 0
            self.cor.y = abs(self.cor.y)
        if self.rect.bottom > MAP_HEIGHT:
            self.rect.bottom = MAP_HEIGHT
            self.cor.y = -abs(self.cor.y)

        self.angle %= 360
        self.image = pygame.transform.rotozoom(self.original_image, self.angle, 1.0)
        self.rect = self.image.get_rect(center=self.rect.center)


quaffle = Ball(quaffle_img, (MAP_WIDTH // 2, MAP_HEIGHT // 2), "quaffle")
bludger = Ball(bludger_img, (int(MAP_WIDTH * 0.60), int(MAP_HEIGHT * 0.30)), "bludger")
snitch = Ball(snitch_frames, (int(MAP_WIDTH * 0.60), int(MAP_HEIGHT * 0.25)), "snitch")
balls_group = [quaffle, bludger, snitch]


class Player:
    def __init__(self, x=0, y=0, team="gryffindor", role="chaser", own_hoop=None,
                 target_hoop=None, human=False):
        self.x = x
        self.y = y
        self.pos = pygame.Vector2(x, y)
        self.start_pos = pygame.Vector2(x, y)
        self.team = team
        self.role = role
        self.human = human
        self.own_hoop = own_hoop
        self.target_hoop = target_hoop
        self.image = player_gryffindor if team == "gryffindor" else player_slythrein
        self.face = pygame.Vector2(1 if team == "gryffindor" else -1, 0)
        self.direction = pygame.math.Vector2(0, 0)
        self.khockback_cor = pygame.math.Vector2(0, 0)
        self.speed = scale(5)
        self.health = 100
        self.mana = 100
        self.stamina = 100
        self.current_animation = "Health"
        self.current_frame = 0
        self.animation_speed = 0.1
        self.last_update_time = time.time()
        self.last = "nothing"
        self.reaction_speed = 0.5
        self.stun_time = 0
        self.regain_speed = 80
        self.rect = self.image.get_rect(center=(int(self.pos.x), int(self.pos.y)))
        self.cooldown_time = 0.0
        self.inv_timer = 0.0
        self.steal_cooldown = 0.0
        self.steal_range = 70 * SCALE
        self.steal_chance = 0.65
        self.skill = "Nothing"

    def do(self, name):
        self.last = name

    def ai_direction(self, quaffle, bludger, snitch):
        if self.role == "seeker":
            target = pygame.Vector2(snitch.rect.center)
        elif self.role == "chaser":
            if quaffle.holder is self:
                target = pygame.Vector2(self.target_hoop.rect.center)
            elif quaffle.holder is not None:
                target = pygame.Vector2(quaffle.holder.rect.center)
            else:
                target = pygame.Vector2(quaffle.rect.center)
        elif self.role == "beater":
            target = pygame.Vector2(bludger.rect.center)
        else:
            guard_x = self.own_hoop.rect.centerx + (60 * SCALE if self.team == "gryffindor" else -60 * SCALE)
            top = self.own_hoop.rect.centery - 120 * SCALE
            bottom = self.own_hoop.rect.centery + 120 * SCALE
            guard_y = max(top, min(bottom, quaffle.rect.centery))
            target = pygame.Vector2(guard_x, guard_y)

        diff = target - self.pos
        if diff.length() > 10:
            return diff.normalize()
        return pygame.math.Vector2(0, 0)

    def update(self, dt, quaffle, bludger, snitch, boost=False):
        if self.stun_time > 0:
            self.stun_time = self.stun_time - 1
        if self.inv_timer > 0:
            self.inv_timer = self.inv_timer - dt
        if self.cooldown_time > 0:
            self.cooldown_time = self.cooldown_time - dt
        if self.steal_cooldown > 0:
            self.steal_cooldown = self.steal_cooldown - dt
        if self.mana < 100:
            self.mana = min(100, self.mana + self.regain_speed * dt)

        if not self.human:
            self.direction = self.ai_direction(quaffle, bludger, snitch)

        if self.direction.length() > 0:
            self.face = pygame.Vector2(self.direction)
            move_dir = self.direction.normalize()
        else:
            move_dir = pygame.math.Vector2(0, 0)

        if self.stun_time > 0:
            move_dir = move_dir * 0.3

        boost_multiplier = 2.0 if boost else 1.0
        effective_speed = self.speed * boost_multiplier

        self.pos = self.pos + move_dir * effective_speed + self.khockback_cor * dt
        self.khockback_cor *= max(0.0, 1.0 - 10.0 * dt)

        self.pos.x = max(scale(20), min(MAP_WIDTH - scale(20), self.pos.x))
        self.pos.y = max(scale(20), min(MAP_HEIGHT - scale(20), self.pos.y))
        self.rect.center = (int(self.pos.x), int(self.pos.y))
        self.x = self.pos.x
        self.y = self.pos.y

        now = time.time()
        if now - self.last_update_time > self.animation_speed:
            self.current_frame = self.current_frame + 1
            if self.current_frame >= len(animations_1[self.current_animation]):
                self.current_frame = 0
            self.last_update_time = now
        if self.human:
            anim = "Health"
            if self.mana < 40:
                anim = "Mana"
            if self.stamina < 40:
                anim = "Stamina"
            self.current_animation = anim

    def draw(self, surface, cam_x=0, cam_y=0):
        if self.face.x < 0:
            image = pygame.transform.flip(self.image, True, False)
        else:
            image = self.image
        draw_x = int(self.pos.x) - cam_x - image.get_width() // 2
        draw_y = int(self.pos.y) - cam_y - image.get_height() // 2
        surface.blit(image, (draw_x, draw_y))
        if self.human:
            pygame.draw.rect(surface, (0, 220, 255),
                             (draw_x, draw_y, image.get_width(), image.get_height()), 2)


all_players_list = []
for i, role in enumerate(["chaser", "beater", "seeker", "keeper"]):
    row_y = int(MAP_HEIGHT * 0.20) + i * int(MAP_HEIGHT * 0.18)
    all_players_list.append(
        Player(int(MAP_WIDTH * 0.18), row_y, "gryffindor", role,
               own_hoop=gryffindor_hoop, target_hoop=slythrein_hoop,
               human=(CHOSEN_TEAM == "gryffindor" and CHOSEN_ROLE == role)))
    all_players_list.append(
        Player(int(MAP_WIDTH * 0.82), row_y, "slythrein", role,
               own_hoop=slythrein_hoop, target_hoop=gryffindor_hoop,
               human=(CHOSEN_TEAM == "slythrein" and CHOSEN_ROLE == role)))

player = all_players_list[0]
for p in all_players_list:
    if p.human:
        player = p


def distance(a, b):
    return pygame.math.Vector2(a).distance_to(pygame.math.Vector2(b))


def check_match_end():
    global game_over, winner
    for team_name in scores:
        if scores[team_name] >= MATCH_POINTS:
            game_over = True
            winner = team_name
            print(team_name.title(), "wins the match!", scores)
            add_message(team_name.title() + " WINS THE MATCH!", (255, 220, 80))
            result_panel.set_lines([
                team_name.title() + " WIN",
                "Gryffindor " + str(scores["gryffindor"]) + "  :  " + str(scores["slythrein"]) + " Slytherin",
                "YOU WIN" if team_name == CHOSEN_TEAM else "YOU LOSE",
                "(R to restart)",
            ], font, (255, 220, 80))


def catch_snitch(catcher):
    scores[catcher.team] = scores[catcher.team] + 150
    print(catcher.team.title(), "caught the Snitch! +150   Score:", scores)
    add_message(catcher.team.title() + " caught the Snitch! +150", (255, 255, 120))
    snitch.reset((MAP_WIDTH // 2, MAP_HEIGHT // 2))
    catcher.do("Catch")
    check_match_end()


def reset_after_goal(quaffle, all_players):
    quaffle.reset((MAP_WIDTH // 2, MAP_HEIGHT // 2))
    for p in all_players:
        p.pos = pygame.math.Vector2(p.start_pos)
        p.rect.center = (int(p.start_pos.x), int(p.start_pos.y))
        p.khockback_cor.update(0, 0)
        p.stun_time = 0
        p.steal_cooldown = 0.0


def player_collision(p1, p2, bounce_power=450.0):
    if not p1.rect.colliderect(p2.rect):
        return
    delta = pygame.math.Vector2(p1.rect.center) - pygame.math.Vector2(p2.rect.center)
    if delta.length() == 0:
        delta = pygame.math.Vector2(1, 0)
    lap_x = (p1.rect.width + p2.rect.width) / 2 - abs(delta.x)
    lap_y = (p1.rect.height + p2.rect.height) / 2 - abs(delta.y)
    if lap_x < lap_y:
        move_dir = 1 if delta.x >= 0 else -1
        p1.pos.x += move_dir * (lap_x / 2)
        p2.pos.x -= move_dir * (lap_x / 2)
        p1.khockback_cor.x += move_dir * bounce_power
        p2.khockback_cor.x -= move_dir * bounce_power
    else:
        move_dir = 1 if delta.y >= 0 else -1
        p1.pos.y += move_dir * (lap_y / 2)
        p2.pos.y -= move_dir * (lap_y / 2)
        p1.khockback_cor.y += move_dir * bounce_power
        p2.khockback_cor.y -= move_dir * bounce_power
    p1.rect.center = (int(p1.pos.x), int(p1.pos.y))
    p2.rect.center = (int(p2.pos.x), int(p2.pos.y))


def allowed_actions(player):
    if player.role == "chaser":
        return ["Tackle", "Throw", "Pickup"]
    if player.role == "seeker":
        return ["Tackle", "Catch"]
    if player.role == "keeper":
        return ["Tackle", "Defend", "Pickup"]
    return ["Tackle", "Parry"]


def do_role_action(player, index):
    role_actions = allowed_actions(player)
    if index < len(role_actions):
        take_action(player, role_actions[index])
    else:
        print(player.role.title(), "has no action on key", index + 1)


def take_action(player, action):
    global running, paused, game_state, game_starts, game_over, winner
    global under_active, play_time

    if action not in allowed_actions(player) and action not in ("Pause", "Quit", "Restart"):
        print(player.role.title(), "cannot", action, "- only", ", ".join(allowed_actions(player)))
        return

    if action == "Tackle":
        if player.stun_time > 0:
            print("You are stunned, cannot tackle")
            return
        if player.steal_cooldown > 0:
            print("Tackle on cooldown")
            return
        player.steal_cooldown = 1.2
        if quaffle.holder is not None and quaffle.holder.team != player.team:
            if distance(player.pos, quaffle.holder.pos) <= player.steal_range:
                if random.random() < player.steal_chance:
                    stolen_from = quaffle.holder
                    quaffle.holder = player
                    push = stolen_from.pos - player.pos
                    if push.length() > 0:
                        stolen_from.khockback_cor += push.normalize() * 300 * SCALE
                    stolen_from.stun_time = 24
                    player.do("Tackle")
                else:
                    player.do("Tackle (missed)")
        else:
            print("Nobody to tackle")

    elif action == "Pickup":
        if quaffle.holder is None and distance(player.pos, quaffle.rect.center) < 90 * SCALE:
            quaffle.holder = player
            quaffle.cor.update(0, 0)
            player.do("Pickup")

    elif action == "Drop":
        if quaffle.holder is player:
            quaffle.holder = None
            quaffle.cor = pygame.math.Vector2(player.face) * 240 * SCALE
            player.do("Drop")

    elif action == "Attack":
        if player.role == "beater":
            target = None
            for other in all_players_list:
                if other.team != player.team:
                    if target is None or distance(player.pos, other.pos) < distance(player.pos, target.pos):
                        target = other
            if target is not None:
                aim = pygame.math.Vector2(target.pos) - pygame.math.Vector2(bludger.rect.center)
                if aim.length() > 0:
                    bludger.cor = aim.normalize() * 700 * SCALE
                player.do("Attack")

    elif action == "Defend":
        if player.role == "keeper":
            player.pos = pygame.math.Vector2(player.own_hoop.rect.centerx, player.own_hoop.rect.centery)
            player.rect.center = (int(player.pos.x), int(player.pos.y))
            player.do("Defend")

    elif action == "Catch":
        if player.role == "seeker" and distance(player.pos, snitch.rect.center) < 90 * SCALE:
            catch_snitch(player)
        else:
            print("Nothing to catch")

    elif action == "Dodge":
        player.inv_timer = 1.0
        player.khockback_cor.update(0, 0)
        player.do("Dodge")

    elif action == "Throw":
        if quaffle.holder is player:
            quaffle.holder = None
            aim = pygame.math.Vector2(player.target_hoop.rect.center) - player.pos
            if aim.length() > 0:
                quaffle.cor = aim.normalize() * 900 * SCALE
            player.do("Throw")

    elif action == "Hit":
        if player.role == "beater":
            aiming_at = None
            for other in all_players_list:
                if other.team != player.team:
                    if aiming_at is None or distance(player.pos, other.pos) < distance(player.pos, aiming_at.pos):
                        aiming_at = other
            if aiming_at is not None:
                aim = pygame.math.Vector2(aiming_at.pos) - pygame.math.Vector2(bludger.rect.center)
                if aim.length() > 0:
                    bludger.cor = aim.normalize() * 700 * SCALE
                player.do("Hit")

    elif action == "Block":
        player.do("Block")

    elif action == "Parry":
        player.inv_timer = 0.6
        player.do("Parry")

    elif action == "Pause":
        paused = not paused
        player.do("Pause")

    elif action == "Quit":
        player.do("Quit")
        running = False

    elif action == "Restart":
        scores["gryffindor"] = 0
        scores["slythrein"] = 0
        game_over = False
        winner = ""
        play_time = 0.0
        under_active = False
        game_state = "GAME"
        game_starts = True
        reset_after_goal(quaffle, all_players_list)
        snitch.reset((MAP_WIDTH // 2, MAP_HEIGHT // 2))
        bludger.reset((int(MAP_WIDTH * 0.60), int(MAP_HEIGHT * 0.30)))
        player.do("Restart")

    else:
        print("Unknown action:", action)


while running:
    dt = clock.tick(60) / 1000.0
    if dt > 0.05:
        dt = 0.05
    frame_timer = frame_timer + 1
    if frame_timer >= 20:
        frame_timer = 0
        frame = 1 - frame

    keys = pygame.key.get_pressed()

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
            running = False
        elif event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
            game_starts = True
            game_state = "GAME"
            menu_open = False
        elif event.type == pygame.KEYDOWN and event.key == pygame.K_m:
            game_state = "MENU"
            menu_open = True
        elif event.type == pygame.KEYDOWN and event.key == pygame.K_1:
            do_role_action(player, 0)
        elif event.type == pygame.KEYDOWN and event.key == pygame.K_2:
            do_role_action(player, 1)
        elif event.type == pygame.KEYDOWN and event.key == pygame.K_3:
            do_role_action(player, 2)
        elif event.type == pygame.KEYDOWN and event.key == pygame.K_4:
            do_role_action(player, 3)
        elif event.type == pygame.KEYDOWN and event.key == pygame.K_p:
            take_action(player, "Pause")
        elif event.type == pygame.KEYDOWN and event.key == pygame.K_q:
            take_action(player, "Quit")
        elif event.type == pygame.KEYDOWN and event.key == pygame.K_r:
            take_action(player, "Restart")
        elif event.type == pygame.KEYDOWN and event.key == pygame.K_e and game_state == "UNDER":
            game_state = "GAME"
            player.pos = pygame.Vector2(main_pos)
            player.rect.center = (int(player.pos.x), int(player.pos.y))
        elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if game_state != "GAME" and play_btn.rect.collidepoint(event.pos):
                game_starts = True
                game_state = "GAME"
                menu_open = False
            elif game_state != "GAME" and option_btn.rect.collidepoint(event.pos):
                game_state = "OPTION"
                menu_open = False
            elif game_state != "GAME" and menu_btn.rect.collidepoint(event.pos):
                game_state = "MENU"
                menu_open = True
            elif game_state != "GAME" and quit_btn.rect.collidepoint(event.pos):
                running = False
        elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 3:
            game_state = "MENU"
            menu_open = True

    if not paused and not game_over:
        if game_state == "GAME":
            play_time = play_time + dt

        if game_state == "GAME" and under_active == False and play_time >= under_trigger:
            under_active = True
            under_time_left = UNDER_TIME
            main_pos = pygame.Vector2(player.pos)
            player.pos = pygame.Vector2(100, under_map_H // 2)
            player.rect.center = (int(player.pos.x), int(player.pos.y))
            game_state = "UNDER"

        if game_state == "UNDER":
            under_time_left = under_time_left - dt
            if under_time_left <= 0:
                game_state = "GAME"
                player.pos = pygame.Vector2(main_pos)
                player.rect.center = (int(player.pos.x), int(player.pos.y))
                game_state = "GAME"

            if keys[pygame.K_a]:
                player.pos.x = player.pos.x - under_speed
            if keys[pygame.K_d]:
                player.pos.x = player.pos.x + under_speed
            if keys[pygame.K_w]:
                player.pos.y = player.pos.y - under_speed
            if keys[pygame.K_s]:
                player.pos.y = player.pos.y + under_speed

            if player.pos.x < 0:
                player.pos.x = 0
            if player.pos.x > under_map_W - scale(40):
                player.pos.x = under_map_W - scale(40)
            if player.pos.y < 0:
                player.pos.y = 0
            if player.pos.y > under_map_H - scale(60):
                player.pos.y = under_map_H - scale(60)
            player.rect.center = (int(player.pos.x), int(player.pos.y))

            under_max_x = under_map_W - WINDOW_WIDTH
            under_max_y = under_map_H - WINDOW_HEIGHT
            if under_max_x < 0:
                under_max_x = 0
            if under_max_y < 0:
                under_max_y = 0
            under_x = int(player.pos.x - WINDOW_WIDTH // 2)
            under_y = int(player.pos.y - WINDOW_HEIGHT // 2)
            if under_x < 0:
                under_x = 0
            if under_x > under_max_x:
                under_x = under_max_x
            if under_y < 0:
                under_y = 0
            if under_y > under_max_y:
                under_y = under_max_y

        else:
            player.direction.x = int(keys[pygame.K_RIGHT]) - int(keys[pygame.K_LEFT])
            player.direction.y = int(keys[pygame.K_DOWN]) - int(keys[pygame.K_UP])

            for p in all_players_list:
                boost = keys[pygame.K_SPACE]
                p.update(dt, quaffle, bludger, snitch, boost=boost)

            for i in range(len(all_players_list)):
                for j in range(i + 1, len(all_players_list)):
                    player_collision(all_players_list[i], all_players_list[j])

            for ball in balls_group:
                ball.update(dt)

            if quaffle.holder is None and quaffle.rect.colliderect(player.rect):
                quaffle.holder = player
                print("Picked up Quaffle")
                add_message("Picked up the Quaffle", (200, 220, 255))

            for p in all_players_list:
                if p.inv_timer > 0:
                    continue
                if bludger.rect.colliderect(p.rect):
                    push = p.pos - pygame.math.Vector2(bludger.rect.center)
                    if push.length() == 0:
                        push = pygame.math.Vector2(1, 0)
                    p.khockback_cor += push.normalize() * 600 * SCALE
                    p.stun_time = 60
                    p.inv_timer = 1.0
                    bludger.cor = -push.normalize() * 500 * SCALE
                    bludger.rect.center = (int(p.pos.x + push.normalize().x * 60 * SCALE),
                                           int(p.pos.y + push.normalize().y * 60 * SCALE))
                    print("Hit by Bludger!")
                    if p is player:
                        add_message("Hit by Bludger!", (255, 120, 120))
                    if quaffle.holder is p:
                        quaffle.holder = None

            if quaffle.holder is None:
                for hoop_item in hoops_groups:
                    if hoop_item.rect.colliderect(quaffle.rect):
                        scoring_team = "gryffindor" if hoop_item.team == "slythrein" else "slythrein"
                        scores[scoring_team] = scores[scoring_team] + 10
                        print("10 points to", scoring_team.title(), "! Score:", scores)
                        add_message("GOAL +10  " + scoring_team.title(), (255, 240, 180))
                        reset_after_goal(quaffle, all_players_list)
                        check_match_end()
                        break

        update_messages(dt)

    if player.pos.x > SCREEN_WIDTH // 2:
        is_flipped = True
    else:
        is_flipped = False

    if game_starts == True and game_state == "UNDER":
        screen.blit(under_map, (-under_x, -under_y))
        pygame.draw.rect(screen, (0, 220, 255),
                         (int(player.pos.x) - under_x, int(player.pos.y) - under_y, scale(40), scale(60)))
        under_text = font.render("UNDER MAP  " + str(int(under_time_left)) + "s   (E to leave)", True, (255, 255, 0))
        screen.blit(under_text, (20, 20))

    elif game_starts == True and game_state == "GAME":
        cam_x = int(player.pos.x - WINDOW_WIDTH // 2)
        cam_y = int(player.pos.y - WINDOW_HEIGHT // 2)
        if cam_x < 0:
            cam_x = 0
        if cam_x > MAP_WIDTH - WINDOW_WIDTH:
            cam_x = MAP_WIDTH - WINDOW_WIDTH
        if cam_y < 0:
            cam_y = 0
        if cam_y > MAP_HEIGHT - WINDOW_HEIGHT:
            cam_y = MAP_HEIGHT - WINDOW_HEIGHT

        if is_flipped:
            screen.blit(game_flipped, (-cam_x, -cam_y))
        else:
            screen.blit(game_normal, (-cam_x, -cam_y))

        for p in all_players_list:
            p.draw(screen, cam_x, cam_y)

        for ball in balls_group:
            screen.blit(ball.image, (ball.rect.x - cam_x, ball.rect.y - cam_y))

        screen.blit(animations_1["Health"][player.current_frame], (20, 60))
        screen.blit(animations_1["Mana"][player.current_frame], (scale(70), 60))
        screen.blit(animations_1["Stamina"][player.current_frame], (scale(120), 60))

        draw_score(screen, scores, play_time)
        role_text = small_font.render(
            player.role.title() + "    Mana " + str(int(player.mana)), True, (255, 255, 255))
        screen.blit(role_text, (20, 18))

        role_keys = ""
        for i, act in enumerate(allowed_actions(player)):
            role_keys = role_keys + str(i + 1) + " " + act + "    "
        keys_text = small_font.render("Keys: " + role_keys + "P Pause   R Restart", True, (200, 255, 200))
        screen.blit(keys_text, (20, WINDOW_HEIGHT - scale(70)))

        if player.last != "nothing":
            action_text = small_font.render("Last action: " + player.last, True, (255, 255, 0))
            screen.blit(action_text, (20, WINDOW_HEIGHT - scale(40)))

        if paused:
            pause_text = font.render("PAUSED  (P to resume)", True, (255, 255, 255))
            screen.blit(pause_text, (WINDOW_WIDTH // 2 - scale(180), WINDOW_HEIGHT // 2))

        if game_over:
            result_panel.draw(screen)

    else:
        screen.blit(menu_screen, menu_rect)

        if play_btn.rect.collidepoint(mouse_pos):
            play_btn.image = PLAY_FRAMES[1]
        else:
            play_btn.image = PLAY_FRAMES[0]
        if option_btn.rect.collidepoint(mouse_pos):
            option_btn.image = OPTION_FRAMES[1]
        else:
            option_btn.image = OPTION_FRAMES[0]
        if menu_btn.rect.collidepoint(mouse_pos):
            menu_btn.image = MENU_FRAMES[1]
        else:
            menu_btn.image = MENU_FRAMES[0]
        if quit_btn.rect.collidepoint(mouse_pos):
            quit_btn.image = QUIT_FRAMES[1]
        else:
            quit_btn.image = QUIT_FRAMES[0]

        screen.blit(play_btn.image, play_btn.rect)
        screen.blit(option_btn.image, option_btn.rect)
        screen.blit(menu_btn.image, menu_btn.rect)
        screen.blit(quit_btn.image, quit_btn.rect)

    draw_messages(screen)
    pygame.display.flip()

pygame.quit()