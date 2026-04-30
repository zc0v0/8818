# -*- coding: utf-8 -*-
import pygame
import random
from config import Config

class Pipe:
    def __init__(self, x):
        self.x = x
        self.width = Config.PIPE_WIDTH
        self.gap = Config.PIPE_GAP
        self.passed = False
        
        min_gap_y = 100
        max_gap_y = Config.SCREEN_HEIGHT - self.gap - 100
        self.gap_y = random.randint(min_gap_y, max_gap_y)
        
        self.top_height = self.gap_y
        self.bottom_y = self.gap_y + self.gap
        self.bottom_height = Config.SCREEN_HEIGHT - self.bottom_y
        
        self.top_rect = pygame.Rect(self.x, 0, self.width, self.top_height)
        self.bottom_rect = pygame.Rect(self.x, self.bottom_y, self.width, self.bottom_height)
        
    def update(self):
        self.x -= Config.PIPE_SPEED
        self.top_rect.x = self.x
        self.bottom_rect.x = self.x
        
    def is_off_screen(self):
        return self.x + self.width < 0
        
    def draw(self, screen):
        self._draw_top_pipe(screen)
        self._draw_bottom_pipe(screen)
        
    def _draw_top_pipe(self, screen):
        pipe_body = pygame.Rect(self.x + 5, 0, self.width - 10, self.top_height - 30)
        pygame.draw.rect(screen, Config.GREEN, pipe_body)
        pygame.draw.rect(screen, Config.DARK_GREEN, pipe_body, 2)
        
        highlight = pygame.Rect(self.x + 8, 2, 6, self.top_height - 34)
        pygame.draw.rect(screen, (144, 238, 144), highlight)
        
        pipe_cap = pygame.Rect(self.x, self.top_height - 30, self.width, 30)
        pygame.draw.rect(screen, Config.GREEN, pipe_cap)
        pygame.draw.rect(screen, Config.DARK_GREEN, pipe_cap, 3)
        
        cap_highlight = pygame.Rect(self.x + 5, self.top_height - 28, 8, 24)
        pygame.draw.rect(screen, (144, 238, 144), cap_highlight)
        
    def _draw_bottom_pipe(self, screen):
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
