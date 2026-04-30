# -*- coding: utf-8 -*-
import pygame
import math
from config import Config

class Bird:
    def __init__(self, difficulty=None):
        self.width = Config.BIRD_WIDTH
        self.height = Config.BIRD_HEIGHT
        self.x = Config.BIRD_X
        self.y = Config.SCREEN_HEIGHT // 2
        self.velocity = 0
        self.alive = True
        self.rotation = 0
        self.wing_up = True
        self.wing_timer = 0
        
        if difficulty is None:
            from config import Difficulty
            difficulty = Difficulty.NORMAL
            
        self.difficulty = difficulty
        self.gravity = difficulty["gravity"]
        self.jump_strength = difficulty["jump_strength"]
        
    def jump(self):
        if self.alive:
            self.velocity = self.jump_strength
            
    def update(self):
        if self.alive:
            self.velocity += self.gravity
            self.y += self.velocity
            
            if self.velocity > 0:
                self.rotation = max(-60, -30 - self.velocity * 3)
            else:
                self.rotation = min(30, -self.velocity * 3)
            
            self.wing_timer += 1
            if self.wing_timer > 10:
                self.wing_up = not self.wing_up
                self.wing_timer = 0
                
    def get_collision_rect(self):
        margin_x = 3
        margin_y = 4
        return pygame.Rect(
            self.x + margin_x,
            self.y + margin_y,
            self.width - 2 * margin_x,
            self.height - 2 * margin_y
        )
    
    def get_rect(self):
        return pygame.Rect(self.x, self.y, self.width, self.height)
    
    def check_collision(self, pipes):
        bird_rect = self.get_collision_rect()
        
        if bird_rect.top <= 2 or bird_rect.bottom >= Config.SCREEN_HEIGHT - 2:
            return True
            
        for pipe in pipes:
            if bird_rect.colliderect(pipe.top_rect) or bird_rect.colliderect(pipe.bottom_rect):
                return True
                
        return False
        
    def draw(self, screen):
        bird_surface = self._create_bird_surface()
        
        rotated_bird = pygame.transform.rotate(bird_surface, self.rotation)
        new_rect = rotated_bird.get_rect(center=(self.x + self.width // 2, self.y + self.height // 2))
        
        screen.blit(rotated_bird, new_rect.topleft)
        
    def _create_bird_surface(self):
        surface = pygame.Surface((self.width, self.height), pygame.SRCALPHA)
        
        body_color = Config.YELLOW
        outline_color = Config.ORANGE
        
        body_x = 8
        body_y = 5
        body_width = 28
        body_height = 22
        pygame.draw.ellipse(surface, body_color, (body_x, body_y, body_width, body_height))
        pygame.draw.ellipse(surface, outline_color, (body_x, body_y, body_width, body_height), 2)
        
        eye_x = 22
        eye_y = 8
        pygame.draw.circle(surface, Config.WHITE, (eye_x, eye_y), 5)
        pygame.draw.circle(surface, Config.BLACK, (eye_x + 1, eye_y), 3)
        pygame.draw.circle(surface, Config.WHITE, (eye_x + 2, eye_y - 1), 1)
        
        beak_start_x = 30
        beak_y = 14
        pygame.draw.polygon(surface, Config.ORANGE, [
            (beak_start_x, beak_y),
            (beak_start_x + 12, beak_y + 3),
            (beak_start_x, beak_y + 6)
        ])
        pygame.draw.polygon(surface, (255, 140, 0), [
            (beak_start_x, beak_y),
            (beak_start_x + 12, beak_y + 3),
            (beak_start_x, beak_y + 6)
        ], 1)
        
        wing_offset = -2 if self.wing_up else 2
        wing_x = 5
        wing_y = 12 + wing_offset
        pygame.draw.ellipse(surface, (255, 220, 0), (wing_x, wing_y, 12, 8))
        pygame.draw.ellipse(surface, Config.ORANGE, (wing_x, wing_y, 12, 8), 1)
        
        tail_x = 0
        tail_y = 12
        pygame.draw.polygon(surface, body_color, [
            (tail_x, tail_y),
            (tail_x + 8, tail_y - 3),
            (tail_x + 8, tail_y + 6),
            (tail_x, tail_y + 3)
        ])
        
        return surface
