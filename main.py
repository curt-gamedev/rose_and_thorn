import pygame
import math, random
from pygame import gfxdraw

FPS = 60
WIDTH = 1280
HEIGHT = 720
JUMP_BUTTON = 0
RUN_BUTTON = 2
RESTART_BUTTON = 3

PLAYER_SIZE = 40

PLAYER_WALK_SPEED = 300.0 #was 300.0
PLAYER_RUN_SPEED = 600.0
PLAYER_ACCELERATION = 1600.0 #1800 originally
PLAYER_RUN_ACCELERATION = 2000.0

PLAYER_FRICTION = 2100.0

PLAYER_JUMP_SPEED = 720.0
DOUBLE_JUMP_SPEED = 600.0
JUMP_BUFFER_TIME = 0.10
JUMP_CUT = 0.45

GRAVITY = 1800.0
MAX_FALL_SPEED = 900.0

LEFT_LEVEL_BOUND = 0
BOTTOM_LEVEL_BOUND = HEIGHT + 200
RIGHT_LEVEL_BOUND = 3000
X_CENTER, Y_CENTER = WIDTH //2, HEIGHT //2

CAMERA_LEFT_X = WIDTH * 0.3
CAMERA_RIGHT_X = WIDTH * 0.45

window_surface = pygame.display.set_mode((WIDTH, HEIGHT))

move_left, move_right, run_held = False, False, False
jump_pressed, jump_held, jump_released = False, False, False


GOAL_SIZE = 35
GOAL_COLOR = (120, 255, 180)

MAX_LEVEL = 16

DEFAULT_MAURER_RADIUS = 60

def load_level(level_number):
    print("current_level:", level_number)

    if level_number == 1:
        return {
            "spawn": (120.0, 500.0),
            "platforms": [
                pygame.Rect(0, 620, 330, 40),
                pygame.Rect(500, 620, 1000, 40),
                pygame.Rect(1800, 620, 1200, 40)   
            ],
            "goal": (2500, 500)
        }

    elif level_number == 2:
        return {
            "spawn": (120.0, 500.0),
            "platforms": [
                pygame.Rect(0, 620, 700, 40),
                pygame.Rect(840, 620, 552, 40),
                pygame.Rect(1554, 620, 1000, 40)
            ],
            "deadly_roses": [
                {
                    "x": 770,
                    "y": 560,
                    "radius": DEFAULT_MAURER_RADIUS,
                    "n": 2,
                    "d": 39,
                    "rotation_speed": 0.8,
                },

                {
                    "x": 1473,
                    "y": 375,
                    "radius": DEFAULT_MAURER_RADIUS + 60,
                    "n": 5,
                    "d": 97,
                    "rotation_speed": -1.2,
                }
            ],
            "goal": (2400, 500)
        }

    elif level_number == 3:
        return {
            "spawn": (100.0, 520.0),
            "platforms": [
                pygame.Rect(80, 620, 100, 40),
                pygame.Rect(350, 500, 60, 40),
                pygame.Rect(600, 400, 80, 40)
            ],
            "deadly_roses": [
                {
                    "x": WIDTH//2,
                    "y": 560,
                    "radius": DEFAULT_MAURER_RADIUS + 30,
                    "n": 4,
                    "d": 119,
                    "rotation_speed": 0.9,
                }
            ],
            "goal": (1150, 630)
        }
    
    elif level_number == 4:
        return {
            "spawn": (120.0, 400.0),
            "platforms": [
                pygame.Rect(80, 540, 220, 40),
                pygame.Rect(380, 280, 40, 120),
                pygame.Rect(500, 540, 300, 40),
                pygame.Rect(1230, 540, 290, 40),
                pygame.Rect(2000, 540, 155, 40),
                pygame.Rect(2300, 420, 80, 40)
            ],
            "deadly_roses": [
                {
                    "x": 400,
                    "y": 560,
                    "radius": DEFAULT_MAURER_RADIUS + 30,
                    "n": 6,
                    "d": 71,
                    "rotation_speed": 0.9,
                },
                {
                    "x": 900,
                    "y": 560,
                    "radius": DEFAULT_MAURER_RADIUS + 30,
                    "n": 7,
                    "d": 29,
                    "rotation_speed": -2.2,
                },
                {
                    "x": 1750,
                    "y": 560,
                    "radius": DEFAULT_MAURER_RADIUS + 35,
                    "n": 2,
                    "d": 39,
                    "rotation_speed": 0.4,
                }

            ],
            "goal": (2520, 360)
        }

    elif level_number == 5:
        return {
            "spawn": (120.0, 500.0),
            "platforms": [
                pygame.Rect(0, 620, 550, 40),
                pygame.Rect(700, 620, 400, 40),
                pygame.Rect(550, 480, 150, 40),
                pygame.Rect(1180, 500, 60, 40),
                pygame.Rect(1090, 380, 60, 40),
                pygame.Rect(1180, 260, 60, 40),
                pygame.Rect(50, 140, 1100, 40)
            ],
            "goal": (100, 96)
        }

    elif level_number == 6:
        return {
            "spawn": (120.0, 500.0),
            "platforms": [
                pygame.Rect(0, 620, 1200, 40),
            ],
            "thorns": [
                {
                    "x": 516,  "y": 620,  "width": 32,  "height": 56,  "orientation": "up",
                },
            ],
            "goal": (1100, 500)
        }
    
    elif level_number == 7:
        return {
            "spawn": (100.0, 140.0),
            "platforms": [
                pygame.Rect(0, 180, 300, 40),
                pygame.Rect(484, 380, 300, 40),
                pygame.Rect(940, 600, 300, 40)
            ],
            "thorns": [
                { "x": 284,  "y": 180,  "width": 32,  "height": 56, "orientation": "up" },
                { "x": 500,  "y": 380,  "width": 32,  "height": 56, "orientation": "up" },
                { "x": 536,  "y": 380,  "width": 32,  "height": 56, "orientation": "up" },
                { "x": 732,  "y": 380,  "width": 32,  "height": 56, "orientation": "up" },
                { "x": 768,  "y": 380,  "width": 32,  "height": 56, "orientation": "up" },
                { "x": 64,  "y": 580,  "width": 32,  "height": 56, "orientation": "right" },
                { "x": 64,  "y": 612,  "width": 32,  "height": 56, "orientation": "right" },
                { "x": 1220,  "y": 140,  "width": 32,  "height": 56, "orientation": "left" },
                { "x": 1220,  "y": 108,  "width": 32,  "height": 56, "orientation": "left" }
            ],
            "goal": (1140, 520)
        }

    # needs work
    elif level_number == 8:
        return {
            "spawn": (100.0, 340.0),
            "platforms": [
                pygame.Rect(0, 380, 3000, 40)
                #pygame.Rect()
            ],
            "thorns": [
                { "x": 250, "y": 380, "width": 32, "height": 56, "orientation": "up" },
                { "x": 400, "y": 270, "width": 32, "height": 112, "orientation": "left" },
                { "x": 500, "y": 380, "width": 40, "height": 56, "orientation": "up" },
                { "x": 500, "y": 190, "width": 40, "height": 56, "orientation": "down" },
                { "x": 700, "y": 270, "width": 32, "height": 112, "orientation": "left" },
                { "x": 785, "y": 380, "width": 35, "height": 115, "orientation": "up" },
                { "x": 870, "y": 170, "width": 32, "height": 112, "orientation": "down" },
                { "x": 955, "y": 380, "width": 35, "height": 115, "orientation": "up" },
                { "x": 1040, "y": 170, "width": 32, "height": 112, "orientation": "down" },
                { "x": 1120, "y": 380, "width": 35, "height": 115, "orientation": "up" },

                { "x": 1367, "y": 380, "width": 32, "height": 56, "orientation": "up" },
                { "x": 1400, "y": 380, "width": 32, "height": 56, "orientation": "up" },
                { "x": 1433, "y": 380, "width": 32, "height": 56, "orientation": "up" },

                { "x": 1550, "y": 380, "width": 32, "height": 56, "orientation": "up" },
                { "x": 1583, "y": 380, "width": 32, "height": 56, "orientation": "up" },
                { "x": 1616, "y": 380, "width": 32, "height": 56, "orientation": "up" },

                { "x": 1856, "y": 380, "width": 32, "height": 56, "orientation": "up" },
                { "x": 1889, "y": 380, "width": 32, "height": 56, "orientation": "up" },

                { "x": 2100, "y": 380, "width": 32, "height": 56, "orientation": "up" },
                { "x": 2133, "y": 380, "width": 32, "height": 56, "orientation": "up" },
                { "x": 2166, "y": 380, "width": 32, "height": 56, "orientation": "up" },
                { "x": 2199, "y": 380, "width": 32, "height": 56, "orientation": "up" },

            ],
            "goal": (2500, 300)
        }
    
    # edit this when we return to it 
    elif level_number == 9:
        return {
            "spawn": (120.0, 440.0),
            "platforms": [
                pygame.Rect(0, 480, 900, 40),
                pygame.Rect(1050, 480, 280, 40),
                pygame.Rect(1450, 360, 400, 40),
                pygame.Rect(2450, 550, 500, 40)
            ],
            "deadly_roses": [
                { "x": 300, "y": 300, "radius": DEFAULT_MAURER_RADIUS, "n": 2, "d": 39, "rotation_speed": 0.4 },
                { "x": 500, "y": 500, "radius": DEFAULT_MAURER_RADIUS, "n": 2, "d": 39, "rotation_speed": -0.3 },
                { "x": 760, "y": 300, "radius": DEFAULT_MAURER_RADIUS, "n": 2, "d": 39, "rotation_speed": 0.5 },
                { "x": 2200, "y": 400, "radius": DEFAULT_MAURER_RADIUS + 12, "n": 2, "d": 39, "rotation_speed": -1.2}
            ],
            "thorns": [
                { "x": 300,  "y": 480,  "width": 32,  "height": 56, "orientation": "up" },
                { "x": 500,  "y": 440,  "width": 32,  "height": 56, "orientation": "up" },
                { "x": 630,  "y": 480,  "width": 32,  "height":  56,  "orientation": "up" },
                { "x": 900-32,  "y": 480,  "width": 32,  "height":   56,  "orientation": "up" },
                { "x": 1082,  "y": 480,  "width": 32,  "height":   56,  "orientation": "up" }
            ],
            "goal": (2900, 450)
        }

    elif level_number == 10:
        return {
            "spawn": (100.0, 540.0),
            "platforms": [
                pygame.Rect(0, 580, 1280, 40)
            ],
            "goal": (640, 360)
        }

    elif level_number == 11:
        return {
            "spawn": (100.0, 580.0),
            "platforms": [
                pygame.Rect(0, 620, 480, 40),
                pygame.Rect(550, 400, 300, 40),
                pygame.Rect(1000, 260, 280, 40)
            ],
            "thorns": [
                { "x": 825, "y": 400, "width": 32, "height": 56, "orientation": "up" }
            ],
            "goal": (1180, 200)
        }

    elif level_number == 12:
        return {
            "spawn": (100.0, 550.0),
            "platforms": [
                pygame.Rect(0, 590, 300, 40),
                pygame.Rect(1100, 590, 300, 40),
                pygame.Rect(2200, 590, 500, 40)
            ],
            "deadly_roses": [
                { "x": 513, "y": 566, "radius": DEFAULT_MAURER_RADIUS + 50, "n": 3, "d": 47, "rotation_speed": 0.9 },
                { "x": 1813, "y": 566, "radius": DEFAULT_MAURER_RADIUS + 50, "n": 3, "d": 47, "rotation_speed": -0.9 }
            ],
            "goal": (2500.0, 500.0),
            "camera_zoom": 0.8
        }

    elif level_number == 13:
        return {
            "spawn": (200.0, 200.0),
            "platforms": [
                pygame.Rect(0, 240, 350, 40),
                pygame.Rect(900, 240, 380, 40),
                pygame.Rect(1280, 0, 40, 300),
                pygame.Rect(0, 620, 350, 40),
                pygame.Rect(900, 620, 500, 40)
            ],
            "deadly_roses": [
                { "x": 420, "y": 220, "radius": DEFAULT_MAURER_RADIUS, "n": 2, "d": 1, "rotation_speed": 1.0 },
                { "x": 800, "y": 320, "radius": DEFAULT_MAURER_RADIUS+40, "n": 2, "d": 1, "rotation_speed": 1.0 },
                { "x": 800, "y": 580, "radius": DEFAULT_MAURER_RADIUS+40, "n": 2, "d": 1, "rotation_speed": 1.0 }
            ],
            "goal": (1100.0, 550.0)
        }

    elif level_number == 14:
        return {
            "spawn": (100.0, 600.0),
            "platforms": [
                pygame.Rect(0, 640, 300, 20),
                pygame.Rect(500, 640, 220, 20),
                pygame.Rect(820, 640, 40, 20),
                pygame.Rect(910, 480, 40, 20),
                pygame.Rect(1020, 260, 300, 20),
                pygame.Rect(1150, 535, 40, 20),
                pygame.Rect(1440, 500, 40, 20)
            ],
            "thorns": [
                { "x": 320, "y": 606, "width": 32, "height": 56, "orientation": "up" },
                { "x": 320, "y": 408, "width": 32, "height": 56, "orientation": "down" },
                { "x": 380, "y": 690, "width": 32, "height": 56, "orientation": "up" },
                { "x": 450, "y": 640, "width": 32, "height": 56, "orientation": "up" },
                { "x": 450, "y": 455, "width": 32, "height": 56, "orientation": "down" },
                { "x": 525, "y": 505, "width": 32, "height": 56, "orientation": "up" },
                { "x": 602, "y": 544, "width": 32, "height": 56, "orientation": "up" },
                { "x": 740, "y": 606, "width": 32, "height": 56, "orientation": "up" },
                { "x": 740, "y": 408, "width": 32, "height": 56, "orientation": "down" },
                { "x": 840, "y": 546, "width": 32, "height": 56, "orientation": "up" },
                { "x": 840, "y": 348, "width": 32, "height": 56, "orientation": "down" },
                { "x": 975, "y": 391, "width": 32, "height": 56, "orientation": "up" },
                { "x": 930, "y": 630, "width": 32, "height": 56, "orientation": "up" },
                { "x": 1079, "y": 603, "width": 32, "height": 56, "orientation": "up" },
                { "x": 1176-28, "y": 239, "width": 32, "height": 56, "orientation": "left" },
                { "x": 1176+28, "y": 239, "width": 32, "height": 56, "orientation": "right" },
                { "x": 1176, "y": 199, "width": 32, "height": 56, "orientation": "up" },
                { "x": 1386, "y": 175, "width": 32, "height": 56, "orientation": "up" },
                { "x": 1309, "y": 394, "width": 32, "height": 56, "orientation": "up" },
                { "x": 1386, "y": 261, "width": 32, "height": 56, "orientation": "left" },
                { "x": 1386, "y": 211, "width": 32, "height": 56, "orientation": "left" },
                { "x": 1307, "y": 618, "width": 32, "height": 56, "orientation": "up" }
            ],
            "goal": (1873.0, 366.0)
        }

    elif level_number == 15:
        return {
            "spawn": (100.0, 500.0),
            "platforms": [
                pygame.Rect(0, 540, 200, 20),
                pygame.Rect(1020, 540, 260, 20),
                pygame.Rect(WIDTH, 0, 40, HEIGHT)
            ],
            "deadly_roses": [
                { "x": 650, "y": 195, "radius": DEFAULT_MAURER_RADIUS, "n": 3, "d": 47, "rotation_speed": 1.2, 
                    "move_axis": "y", "move_distance": 100, "move_speed": 1.5 },
                { "x": 650, "y": 455, "radius": DEFAULT_MAURER_RADIUS, "n": 3, "d": 47, "rotation_speed": -1.2,
                    "move_axis": "y", "move_distance": 100, "move_speed": 1.5 }
            ],
            "goal": (1160.0, 500.0)
        }

    #put a moving rose in this level
    elif level_number == 16:
        return {
            "spawn": (100.0, 200.0),
            "platforms": [
                pygame.Rect(0, 240, 299, 40),
                pygame.Rect(700, 640, 640, 40)
            ],
            "deadly_roses": [
                { "x": 1250, "y": 350, "radius": DEFAULT_MAURER_RADIUS+149, "n": 6, "d": 71, "rotation_speed": 1.0 },
                { "x": 750, "y": 400, "radius": DEFAULT_MAURER_RADIUS, "n": 6, "d": 71, "rotation_speed": -1.0,
                    "move_axis": "x", "move_distance": 200, "move_speed": 1.6 }
            ],
            "thorns": [
                { "x": 316,  "y": 240,  "width": 32,  "height": 56, "orientation": "up" },
                { "x": 348,  "y": 240,  "width": 32,  "height": 56, "orientation": "up" },
                { "x": 380,  "y": 240,  "width": 32,  "height": 56, "orientation": "up" },
                { "x": 412,  "y": 240,  "width": 32,  "height": 56, "orientation": "up" },
                { "x": 444,  "y": 240,  "width": 32,  "height": 56, "orientation": "up" },
                { "x": 476,  "y": 240,  "width": 32,  "height": 56, "orientation": "up" },
                { "x": 508,  "y": 240,  "width": 32,  "height": 56, "orientation": "up" },
                { "x": 540,  "y": 240,  "width": 32,  "height": 56, "orientation": "up" },
                { "x": 572,  "y": 240,  "width": 32,  "height": 56, "orientation": "up" },
                { "x": 604,  "y": 240,  "width": 32,  "height": 56, "orientation": "up" },
                { "x": 636,  "y": 240,  "width": 32,  "height": 56, "orientation": "up" },
                { "x": 668,  "y": 240,  "width": 32,  "height": 56, "orientation": "up" },
                { "x": 700,  "y": 240,  "width": 32,  "height": 56, "orientation": "up" },
                { "x": 732,  "y": 240,  "width": 32,  "height": 56, "orientation": "up" },
                { "x": 764,  "y": 240,  "width": 32,  "height": 56, "orientation": "up" },
                { "x": 796,  "y": 240,  "width": 32,  "height": 56, "orientation": "up" },
                { "x": 828,  "y": 240,  "width": 32,  "height": 56, "orientation": "up" },
                { "x": 860,  "y": 240,  "width": 32,  "height": 56, "orientation": "up" },
                { "x": 892,  "y": 240,  "width": 32,  "height": 56, "orientation": "up" },
                { "x": 924,  "y": 560,  "width": 32,  "height": 56, "orientation": "up" },
                { "x": 956,  "y": 560,  "width": 32,  "height": 56, "orientation": "up" },
                { "x": 988,  "y": 560,  "width": 32,  "height": 56, "orientation": "up" },
                { "x": 1020,  "y": 560,  "width": 32,  "height": 56, "orientation": "up" },
            ],
            "goal": (1250.0, 600.0),
            "camera_zoom": 0.8
        }
    
    else:
        raise ValueError(f"Level {level_number} does not exist")

#----------------------------------------------------------------------------------------------------
#--- MAIN--------------------------------------------------------------------------------------------
#----------------------------------------------------------------------------------------------------

def main():
    pygame.init()

    pygame.display.set_caption("simplex")

    gamepad = None

    if pygame.joystick.get_count() > 0:
        #print("controller connected")
        gamepad = pygame.joystick.Joystick(0)
        #print(gamepad)

    clock = pygame.time.Clock()

    # level stuff
    current_level = 1
    level = load_level(current_level)
    platforms = level["platforms"]
    spawn_x, spawn_y = level["spawn"]
    goal_x, goal_y = level["goal"]
    deadly_roses = level.get("deadly_roses", [])
    thorns = level.get("thorns", [])
    double_jump_unlocked = current_level >= 10
    camera_zoom = level.get("camera_zoom", 1.0)
    view_width = int(WIDTH / camera_zoom)
    view_height = int(HEIGHT / camera_zoom)
    game_surface = pygame.Surface((view_width, view_height))

    player_velocity_x = 0.0
    player_velocity_y = 0.0

    # player position
    player_x, player_y = spawn_x, spawn_y
    player_dead = False
    level_complete = False

    double_jump_available = False

    # player hitbox
    player_grounded = False
    jump_buffer_timer = 0.0
    player_rect = pygame.Rect( player_x, player_y, PLAYER_SIZE, PLAYER_SIZE )

    goal_rect = pygame.Rect(goal_x - 30, goal_y - 30, 60, 60)

    camera_x = 0.0
    player_screen_x = 0.0

    pulse_time = 0.0
    rotation = 0.0

    death_shake_timer = 0.0
    was_player_dead = False

    running = True

    dt = 0.0


    while running:
        #print("x:", player_x, " | y:", player_y)
        dt = clock.tick(FPS) / 1000.0

        move_left, move_right, run_held = False, False, False
        jump_pressed, jump_held, jump_released = False, False, False

        # -------------------------
        # EVENTS
        # -------------------------
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            if event.type == pygame.JOYBUTTONDOWN:

                # DEBUG
                #print("button:", event.button) 
                if event.button == 9: # left thumbstick
                    print("player x:", int(player_x), "y:", int(player_y))

                if event.button == JUMP_BUTTON:
                    jump_pressed = True
                    jump_released = False
                if event.button == RESTART_BUTTON and player_dead:
                    player_x = spawn_x
                    player_y = spawn_y
                    player_velocity_x = 0.0
                    player_velocity_y = 0.0
                    camera_x = 0.0
                    player_rect.x = round(player_x)
                    player_rect.y = round(player_y)
                    player_grounded = False
                    player_dead = False
                    double_jump_available = False
                    jump_buffer_timer = 0.0
                    death_shake_timer = 0.0
                    was_player_dead = False
            if event.type == pygame.JOYBUTTONUP:
                if event.button == JUMP_BUTTON:
                    jump_released = True

            # MORE DEBUG design helper
            if event.type == pygame.MOUSEBUTTONDOWN:
                mouse_x, mouse_y = pygame.mouse.get_pos()
                world_x = mouse_x + camera_x
                world_y = mouse_y
                print("world x:", int(world_x), "y:", int(world_y))

        if gamepad:
            
            # D-pad
            if gamepad.get_numhats() > 0:
                hat_x, hat_y = gamepad.get_hat(0)
                if hat_x < 0:
                    move_left = True
                if hat_x > 0:
                    move_right = True

            run_held = gamepad.get_button(RUN_BUTTON)
            #print("run_held ", run_held)
            jump_held = gamepad.get_button(0)

            
        # ------------------------------------------------------------------------------------
        # UPDATE PLAYER
        # ------------------------------------------------------------------------------------

        if run_held:
            current_max_speed = PLAYER_RUN_SPEED
            current_acceleration = PLAYER_RUN_ACCELERATION
        else:
            current_max_speed = PLAYER_WALK_SPEED
            current_acceleration = PLAYER_ACCELERATION

        # - player horizontal movement -
        if not player_dead:
            if move_right:
                player_velocity_x += current_acceleration * dt
                #print("move_right", move_right)
            elif move_left:
                player_velocity_x -= current_acceleration * dt
            else:
                if player_velocity_x > 0:
                    player_velocity_x -= PLAYER_FRICTION * dt
                    player_velocity_x = max(player_velocity_x, 0)
                elif player_velocity_x < 0:
                    player_velocity_x += PLAYER_FRICTION * dt
                    player_velocity_x = min(player_velocity_x, 0)

            player_velocity_x = max(-current_max_speed, min(player_velocity_x, current_max_speed))

            player_x += player_velocity_x * dt

            if player_x < LEFT_LEVEL_BOUND:
                player_x = LEFT_LEVEL_BOUND
                player_velocity_x = 0

            player_rect.x = round(player_x)

            # - horizontal platform collision -
            for platform in platforms:
                if player_rect.colliderect(platform):

                    if player_velocity_x > 0:
                        player_rect.right = platform.left
                        player_x = float(player_rect.x)
                        player_velocity_x = 0.0

                    elif player_velocity_x < 0:
                        player_rect.left = platform.right
                        player_x = float(player_rect.x)
                        player_velocity_x = 0.0

            # - player jumping state -
            if jump_pressed:
                jump_buffer_timer = JUMP_BUFFER_TIME
            else:
                jump_buffer_timer = max(0.0, jump_buffer_timer - dt)

            previous_bottom = player_rect.bottom
            previous_top = player_rect.top

            # - player gravity -
            player_velocity_y += GRAVITY * dt
            player_velocity_y = min(player_velocity_y, MAX_FALL_SPEED)

            player_y += player_velocity_y * dt
            player_rect.y = round(player_y)

            # assume we're airborne until proven otherwise
            player_grounded = False

            # - platform collision -
            for platform in platforms:
                if player_rect.colliderect(platform):
                    #landing on top
                    if player_velocity_y > 0 and previous_bottom <= platform.top:
                        player_rect.bottom = platform.top
                        player_y = float(player_rect.y)
                        player_velocity_y = 0.0
                        player_grounded = True
                    #hitting under side
                    elif player_velocity_y < 0 and previous_top >= platform.bottom:
                        player_rect.top = platform.bottom
                        player_y = float(player_rect.y)
                        player_velocity_y = 0.0

            # - grounded support check -
            if not player_grounded and player_velocity_y >= 0:

                feet_probe = player_rect.move(0, 1)

                for platform in platforms:
                    if feet_probe.colliderect(platform):
                        player_rect.bottom = platform.top
                        player_y = float(player_rect.y)
                        player_velocity_y = 0.0
                        player_grounded = True
                        break

            if player_grounded:
                double_jump_available = double_jump_unlocked

            # - perform buffered jump -
            did_ground_jump = False
            if player_grounded and jump_buffer_timer > 0:
                player_velocity_y = -PLAYER_JUMP_SPEED
                #print("JUMPED")
                player_grounded = False
                jump_buffer_timer = 0.0
                did_ground_jump = True

            # - double jumping - 
            if jump_pressed and not did_ground_jump:
                if not player_grounded and double_jump_unlocked and double_jump_available:
                    player_velocity_y = -DOUBLE_JUMP_SPEED
                    #print("DOUBLE JUMPED")
                    jump_buffer_timer = 0.0
                    double_jump_available = False
                
            # - variable jump height -
            if jump_released and player_velocity_y < 0:
                player_velocity_y *= JUMP_CUT

            # - thorn collision -
            for thorn in thorns:
                a, b, c = get_thorn_collision_triangle(thorn)
                if rect_triangle_collision(
                    player_rect,
                    a,
                    b,
                    c
                ):
                    player_dead = True

        # - death / restart
        if player_rect.top > BOTTOM_LEVEL_BOUND:
            #print("player died")
            player_dead = True

        if player_dead and not was_player_dead:
            death_shake_timer = 0.12
            was_player_dead = player_dead

        player_screen_x = player_x - camera_x

        # - CAMERA STUFF ------------------------------------------
        if player_screen_x > CAMERA_RIGHT_X:
            camera_x = player_x - CAMERA_RIGHT_X
        elif player_screen_x < CAMERA_LEFT_X:
            camera_x = player_x - CAMERA_LEFT_X

        camera_x = max(camera_x, 0)
        camera_x = min(camera_x, RIGHT_LEVEL_BOUND - WIDTH)
        if current_level in (3, 5, 6, 7, 10, 11, 13, 15, 16):
            camera_x = 0

        # - GOAL COLLISION --------------------------------------
        if not level_complete and player_rect.colliderect(goal_rect):
            level_complete = True
            if current_level < MAX_LEVEL:
                current_level += 1
                level = load_level(current_level)
                platforms = level["platforms"]
                spawn_x, spawn_y = level["spawn"]
                goal_x, goal_y = level["goal"]
                deadly_roses = level.get("deadly_roses", [])
                thorns = level.get("thorns", [])
                goal_rect = pygame.Rect(goal_x - 30, goal_y - 30, 60, 60)
                player_x = spawn_x
                player_y = spawn_y
                player_velocity_x = 0.0
                player_velocity_y = 0.0
                player_rect.x = round(player_x)
                player_rect.y = round(player_y)
                player_grounded = False
                player_dead = False
                camera_x = 0.0
                level_complete = False
                double_jump_unlocked = current_level >= 10
                double_jump_available = False
                jump_buffer_timer = 0.0
                camera_zoom = level.get("camera_zoom", 1.0)

                view_width = int(WIDTH / camera_zoom)
                view_height = int(HEIGHT / camera_zoom)

                game_surface = pygame.Surface((view_width, view_height))

            else:
                print("GAME COMPLETE")

        # ------------------------------------------------------------------------------------
        # DRAW
        # ------------------------------------------------------------------------------------
        game_surface.fill((40, 45, 40))

        # - draw platforms
        for platform in platforms:
            draw_rect = platform.move(-camera_x, 0)
            pygame.draw.rect(game_surface, (220, 220, 220), draw_rect)
        
        # - Decorations -
        #circle(200)
        pulse_time += 0.02    
        rotation += 0.03
        current_size = 75 + math.sin(pulse_time) * 10
             
        #maurer_rose(current_size, 6, 71, 1000, 200, 255, int(current_size), 0)
        #rhodonea_curve(window_surface, X_CENTER, Y_CENTER, current_size, 12)
        #rhodonea_curve_rotating(window_surface, X_CENTER, Y_CENTER, 200, 5, rotation)
        #draw_sawblade(window_surface, X_CENTER, Y_CENTER, rotation=rotation)
           

        # - Deadly Roses -
        for rose in deadly_roses:
            rose_x, rose_y = get_rose_position(rose, pulse_time)
            rose_rotation = rotation * rose["rotation_speed"]
            brightness = int(25 * math.sin(pulse_time * 3))
            rose_color = (
                max(0, min(255, 230 + brightness)),
                max(0, min(255,  70 + brightness)),
                max(0, min(255,  45 + brightness))
            )
            circle_color = (
                int(rose_color[0] * 0.45),
                int(rose_color[1] * 0.45),
                int(rose_color[2] * 0.45)
            )
            draw_radius = rose["radius"] + math.sin(pulse_time * 2.5) * 3
            collision_radius = rose["radius"] - 5
            pygame.draw.circle(
                game_surface,
                circle_color,
                ( int(rose_x - camera_x), int(rose_y) ),
                 int(collision_radius),
                 1
            )
            maurer_rose_rotating(
                game_surface,
                draw_radius,
                rose["n"],
                rose["d"],
                rose_x - camera_x,
                rose_y,
                rose_rotation,
                rose_color
            )
            if rect_circle_collision(
                player_rect,
                rose_x,
                rose_y,
                collision_radius
            ):
                player_dead = True

        # Thorns 
        for thorn in thorns:
            draw_thorn(
                game_surface,
                thorn["x"] - camera_x,
                thorn["y"],
                thorn["width"],
                thorn["height"],
                thorn.get("orientation", "up")
            )

        # draw Player
        player_draw_rect = player_rect.move(-camera_x, 0)
        pygame.draw.rect(game_surface, (137, 207, 240), player_draw_rect)

        # draw Goal
        goal_pulse = GOAL_SIZE + math.sin(pulse_time * 2.0) * 4.0
        rhodonea_curve_rotating(game_surface, goal_x - camera_x, goal_y, goal_pulse, 5, rotation, GOAL_COLOR)


        scaled_surface = pygame.transform.smoothscale(game_surface,(WIDTH, HEIGHT))
        shake_x = 0
        shake_y = 0
        if death_shake_timer > 0:
            death_shake_timer -= dt
            shake_strength = 5
            shake_x = random.randint(-shake_strength, shake_strength)
            shake_y = random.randint(-shake_strength, shake_strength)
        #window_surface.fill(30,30,30)
        window_surface.blit(scaled_surface, (shake_x, shake_y))

        pygame.display.flip()

    pygame.quit()

def maurer_rose(size, N, D, X, Y, R, G, B):
    n = N
    d = D
    x, y = X, Y
    r,g,b = R, G, B
    previous_point = None
    for i in range(361):
        angle = math.radians(i * d)
        _r = size * math.sin(n * angle)
        x = X + _r * math.cos(angle)
        y = Y + _r * math.sin(angle)
        current_point = (int(x), int(y))
        if previous_point is not None:
            pygame.draw.line(window_surface, (clamp(r, 0, 255), clamp(g, 0, 255), clamp(b, 0, 255)), previous_point, current_point)
        previous_point = current_point
        #gfxdraw.pixel(window_surface, int(x), int(y), (255, 255, 255))
        #ones to try is N2,D39  3/47   4/31   5/97   6/71    7/19

def maurer_rose_rotating(
    surface,
    size,
    n,
    d,
    center_x,
    center_y,
    rotation=0.0,
    color=(255, 80, 50)
):
    previous_point = None

    cos_r = math.cos(rotation)
    sin_r = math.sin(rotation)

    for i in range(361):
        angle = math.radians(i * d)

        radius = size * math.sin(n * angle)

        x = radius * math.cos(angle)
        y = radius * math.sin(angle)

        rotated_x = x * cos_r - y * sin_r
        rotated_y = x * sin_r + y * cos_r

        current_point = (
            int(center_x + rotated_x),
            int(center_y + rotated_y)
        )

        if previous_point is not None:
            pygame.draw.aaline(
                surface,
                color,
                previous_point,
                current_point,
                1
            )

        previous_point = current_point

def get_rose_position(rose, time):

    rose_x = rose["x"]
    rose_y = rose["y"]

    move_axis = rose.get("move_axis", None)

    if move_axis is not None:

        distance = rose.get("move_distance", 0)
        speed = rose.get("move_speed", 1.0)

        offset = math.sin(time * speed) * distance

        if move_axis == "x":
            rose_x += offset

        elif move_axis == "y":
            rose_y += offset

    return rose_x, rose_y

def circle(rad):
    r = rad
    x = X_CENTER
    y = Y_CENTER
    for i in range(361):
        angle = math.radians(i)
        x = X_CENTER + r * math.cos(angle)
        y = Y_CENTER+  r * math.sin(angle)
        gfxdraw.pixel(window_surface, int(x), int(y), (255, 255, 255))

def rhodonea_curve(surface, center_x, center_y, size, k):
    for i in range(3600):
        angle = math.radians(i / 10)

        r = size * math.cos(k * angle)

        x = center_x + r * math.cos(angle)
        y = center_y + r * math.sin(angle)

        gfxdraw.pixel(
            surface,
            int(x),
            int(y),
            (255, 255, 255)
        )

def rhodonea_curve_rotating(surface, center_x, center_y, size, k, rotation=0, color=(255,255,255)):
    for i in range(3600):
        angle = math.radians(i / 10)

        r = size * math.cos(k * angle)

        x = r * math.cos(angle)
        y = r * math.sin(angle)

        # rotate the point
        cos_r = math.cos(rotation)
        sin_r = math.sin(rotation)

        rotated_x = x * cos_r - y * sin_r
        rotated_y = x * sin_r + y * cos_r

        screen_x = center_x + rotated_x
        screen_y = center_y + rotated_y

        gfxdraw.pixel(
            surface,
            int(screen_x),
            int(screen_y),
            color
        )

def draw_sawblade(
    surface,
    center_x,
    center_y,
    inner_radius=70,
    outer_radius=90,
    teeth=16,
    rotation=0.0,
    color=(220, 220, 220)
):
    points = []

    # Two points per tooth:
    # one inner point, one outer point
    total_points = teeth * 2

    for i in range(total_points):
        angle = rotation + (i / total_points) * math.tau

        if i % 2 == 0:
            radius = inner_radius
        else:
            radius = outer_radius

        x = center_x + math.cos(angle) * radius
        y = center_y + math.sin(angle) * radius

        points.append((int(x), int(y)))

    # Connect the teeth
    pygame.draw.lines(
        surface,
        color,
        True,
        points,
        2
    )

    # Inner blade circle
    pygame.draw.circle(
        surface,
        color,
        (center_x, center_y),
        inner_radius - 10,
        2
    )

    # Center hub
    pygame.draw.circle(
        surface,
        color,
        (center_x, center_y),
        18,
        2
    )

    # Tiny axle hole
    pygame.draw.circle(
        surface,
        color,
        (center_x, center_y),
        5,
        1
    )

def clamp(n, min_val, max_val):
    if n < min_val:
        return min_val
    if n > max_val:
        return max_val
    return n

def rect_circle_collision(rect, circle_x, circle_y, radius):
    closest_x = max(rect.left, min(circle_x, rect.right))
    closest_y = max(rect.top, min(circle_y, rect.bottom))

    dx = circle_x - closest_x
    dy = circle_y - closest_y

    return dx * dx + dy * dy <= radius * radius

def bezier_point(p0, p1, p2, t):
    u = 1.0 - t
    x = (
        u * u * p0[0]
        + 2 * u * t * p1[0]
        + t * t * p2[0]
    )
    y = (
        u * u * p0[1]
        + 2 * u * t * p1[1]
        + t * t * p2[1]
    )
    return int(x), int(y)

def transform_thorn_point(local_x, local_y, x, y, orientation):

    if orientation == "up":
        rotated_x = local_x
        rotated_y = local_y

    elif orientation == "down":
        rotated_x = -local_x
        rotated_y = -local_y

    elif orientation == "left":
        rotated_x = local_y
        rotated_y = -local_x

    elif orientation == "right":
        rotated_x = -local_y
        rotated_y = local_x

    else:
        raise ValueError(f"Unknown thorn orientation: {orientation}")

    return (
        int(x + rotated_x),
        int(y + rotated_y)
    )

def draw_thorn(
    surface,
    x,
    y,
    width=32,
    height=56,
    orientation="up",
    color=(230, 70, 45)
):

    # Local thorn coordinates.
    # Base center is always (0, 0).
    left_base = (-width / 2, 0)
    right_base = (width / 2, 0)
    tip = (0, -height)

    # Push the sides outward to create the curve
    left_control = (
        -width * 0.60,
        -height * 0.45
    )

    right_control = (
        width * 0.60,
        -height * 0.45
    )

    segments = 12

    left_points = []
    right_points = []

    for i in range(segments + 1):
        t = i / segments

        # Get points along the two curved sides
        left_local = bezier_point(
            left_base,
            left_control,
            tip,
            t
        )

        right_local = bezier_point(
            right_base,
            right_control,
            tip,
            t
        )

        # Rotate them into the desired orientation
        left_points.append(
            transform_thorn_point(
                left_local[0],
                left_local[1],
                x,
                y,
                orientation
            )
        )

        right_points.append(
            transform_thorn_point(
                right_local[0],
                right_local[1],
                x,
                y,
                orientation
            )
        )

    # Outer curved sides
    pygame.draw.aalines(
        surface,
        color,
        False,
        left_points
    )

    pygame.draw.aalines(
        surface,
        color,
        False,
        right_points
    )

    # Base line
    screen_left_base = transform_thorn_point(
        left_base[0],
        left_base[1],
        x,
        y,
        orientation
    )

    screen_right_base = transform_thorn_point(
        right_base[0],
        right_base[1],
        x,
        y,
        orientation
    )

    pygame.draw.aaline(
        surface,
        color,
        screen_left_base,
        screen_right_base
    )

    # Darker internal framework
    inner_color = (
        int(color[0] * 0.65),
        int(color[1] * 0.65),
        int(color[2] * 0.65)
    )

    for i in range(1, segments, 2):
        pygame.draw.aaline(
            surface,
            inner_color,
            left_points[i],
            right_points[segments - i]
        )

def point_in_triangle(point, a, b, c):
    def sign(p1, p2, p3):
        return (
            (p1[0] - p3[0]) * (p2[1] - p3[1])
            - (p2[0] - p3[0]) * (p1[1] - p3[1])
        )

    d1 = sign(point, a, b)
    d2 = sign(point, b, c)
    d3 = sign(point, c, a)

    has_negative = d1 < 0 or d2 < 0 or d3 < 0
    has_positive = d1 > 0 or d2 > 0 or d3 > 0

    return not (has_negative and has_positive)

def rect_triangle_collision(rect, a, b, c):

    # triangle point inside player
    if (
        rect.collidepoint(a)
        or rect.collidepoint(b)
        or rect.collidepoint(c)
    ):
        return True

    # player corner inside triangle
    corners = [
        rect.topleft,
        rect.topright,
        rect.bottomleft,
        rect.bottomright
    ]

    for corner in corners:
        if point_in_triangle(corner, a, b, c):
            return True

    # triangle edge crossing player
    if rect.clipline(a, b):
        return True

    if rect.clipline(b, c):
        return True

    if rect.clipline(c, a):
        return True

    return False

def get_thorn_collision_triangle(thorn):

    x = thorn["x"]
    y = thorn["y"]
    width = thorn["width"]
    height = thorn["height"]
    orientation = thorn.get("orientation", "up")

    # Slightly smaller than the visible thorn
    left_base = (-width / 2 + 4, -2)
    right_base = (width / 2 - 4, -2)
    tip = (0, -height + 5)

    a = transform_thorn_point(
        left_base[0],
        left_base[1],
        x,
        y,
        orientation
    )

    b = transform_thorn_point(
        tip[0],
        tip[1],
        x,
        y,
        orientation
    )

    c = transform_thorn_point(
        right_base[0],
        right_base[1],
        x,
        y,
        orientation
    )

    return a, b, c





if __name__ == "__main__":
    main()