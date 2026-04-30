# -*- coding: utf-8 -*-
class Config:
    SCREEN_WIDTH = 520
    SCREEN_HEIGHT = 720
    FPS = 60
    
    BIRD_WIDTH = 42
    BIRD_HEIGHT = 32
    BIRD_X = 100
    
    SKY_BLUE = (135, 206, 235)
    DARK_GREEN = (34, 139, 34)
    GREEN = (76, 175, 80)
    YELLOW = (255, 215, 0)
    ORANGE = (255, 165, 0)
    WHITE = (255, 255, 255)
    BROWN = (139, 69, 19)
    BLACK = (0, 0, 0)
    RED = (255, 0, 0)
    GRAY = (128, 128, 128)
    BLUE = (0, 0, 255)

class Difficulty:
    EASY = {
        "name": "简单",
        "gravity": 0.4,
        "jump_strength": -6.5,
        "pipe_gap": 220,
        "pipe_width": 60,
        "pipe_speed": 2.0,
        "pipe_spawn_interval": 2200,
        "min_pipe_distance": 320
    }
    
    NORMAL = {
        "name": "普通",
        "gravity": 0.45,
        "jump_strength": -7.2,
        "pipe_gap": 200,
        "pipe_width": 65,
        "pipe_speed": 2.5,
        "pipe_spawn_interval": 1900,
        "min_pipe_distance": 280
    }
    
    HARD = {
        "name": "困难",
        "gravity": 0.5,
        "jump_strength": -8.0,
        "pipe_gap": 180,
        "pipe_width": 70,
        "pipe_speed": 3.2,
        "pipe_spawn_interval": 1600,
        "min_pipe_distance": 250
    }
    
    EXTREME = {
        "name": "极限",
        "gravity": 0.55,
        "jump_strength": -8.5,
        "pipe_gap": 160,
        "pipe_width": 75,
        "pipe_speed": 4.0,
        "pipe_spawn_interval": 1300,
        "min_pipe_distance": 220
    }
