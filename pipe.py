# -*- coding: utf-8 -*-
import pygame
import random
from config import Config

class Pipe:
    def __init__(self, x, difficulty=None):
        self.x = x
        
        if difficulty is None:
            from config import Difficulty
            difficulty = Difficulty.NORMAL
            
        self.difficulty = difficulty
        self.width = difficulty["pipe_width"]
        self.gap = difficulty["pipe_gap"]
        self.pipe_speed = difficulty["pipe_speed"]
        self.passed = False
        
        min_gap_y = 100
        max_gap_y = Config.SCREEN_HEIGHT - self.gap - 120
        self.gap_y = random.randint(min_gap_y, max_gap_y)
        
        self.top_height = self.gap_y
        self.bottom_y = self.gap_y + self.gap
        self.bottom_height = Config.SCREEN_HEIGHT - self.bottom_y
        
        self.top_rect = pygame.Rect(self.x, 0, self.width, self.top_height)
        self.bottom_rect = pygame.Rect(self.x, self.bottom_y, self.width, self.bottom_height)
        
    def update(self):
        self.x -= self.pipe_speed
        self.top_rect.x = self.x
        self.bottom_rect.x = self.x
        
    def is_off_screen(self):
        return self.x + self.width < -10
        
    def draw(self, screen):
        self._draw_top_pipe(screen)
        self._draw_bottom_pipe(screen)
        
    def _draw_top_pipe(self, screen):
        if self.top_height > 30:
            pipe_body = pygame.Rect(self.x + 5, 0, self.width - 10, self.top_height - 30)
            pygame.draw.rect(screen, Config.GREEN, pipe_body)
            pygame.draw.rect(screen, Config.DARK_GREEN, pipe_body, 2)
            
            highlight = pygame.Rect(self.x + 8, 2, 6, self.top_height - 34)
            pygame.draw.rect(screen, (144, 238, 144), highlight)
        
        pipe_cap = pygame.Rect(self.x, max(0, self.top_height - 30), self.width, min(30, self.top_height))
        pygame.draw.rect(screen, Config.GREEN, pipe_cap)
        pygame.draw.rect(screen, Config.DARK_GREEN, pipe_cap, 3)
        
        if self.top_height > 10:
            cap_highlight = pygame.Rect(self.x + 5, max(2, self.top_height - 28), 8, min(24, self.top_height - 4))
            pygame.draw.rect(screen, (144, 238, 144), cap_highlight)
        
    def _draw_bottom_pipe(self, screen):
        if self.bottom_height > 30:
            pipe_cap = pygame.Rect(self.x, self.bottom_y, self.width, 30)
            pygame.draw.rect(screen, Config.GREEN, pipe_cap)
            pygame.draw.rect(screen, Config.DARK_GREEN, pipe_cap, 3)
            
            cap_highlight = pygame.Rect(self.x + 5, self.bottom_y + 2, 8, 24)
            pygame.draw.rect(screen, (144, 238, 144), cap_highlight)
        
            pipe_body = pygame.Rect(self.x + 5, self.bottom_y + 30, self.width - 10, self.bottom_height - 30)
            pygame.draw.rect(screen, Config.GREEN, pipe_body)
            pygame.draw.rect(screen, Config.DARK_GREEN, pipe_body, 2)
            
            highlight = pygame.Rect(self.x + 8, self.bottom_y + 32, 6, self.bottom_height - 34)
            pygame.draw.rect(screen, (144, 238, 144), highlight)
