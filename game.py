# -*- coding: utf-8 -*-
import pygame
import sys
from bird import Bird
from pipe import Pipe
from config import Config

class Game:
    def __init__(self, screen):
        self.screen = screen
        self.bird = Bird()
        self.pipes = []
        self.score = 0
        self.game_state = "playing"
        self.last_pipe_spawn = 0
        self.ground_offset = 0
        
        try:
            self.font_large = pygame.font.Font("C:/Windows/Fonts/simhei.ttf", 48)
            self.font_medium = pygame.font.Font("C:/Windows/Fonts/simhei.ttf", 32)
            self.font_small = pygame.font.Font("C:/Windows/Fonts/simhei.ttf", 24)
        except:
            self.font_large = pygame.font.SysFont("arial", 48, bold=True)
            self.font_medium = pygame.font.SysFont("arial", 32, bold=True)
            self.font_small = pygame.font.SysFont("arial", 24, bold=True)
            
        self.clouds = []
        self._generate_clouds()
        self.mountains = []
        self._generate_mountains()
        
    def _generate_clouds(self):
        import random
        for i in range(5):
            cloud = {
                "x": random.randint(0, Config.SCREEN_WIDTH),
                "y": random.randint(50, 200),
                "width": random.randint(60, 100),
                "speed": random.uniform(0.3, 0.7)
            }
            self.clouds.append(cloud)
            
    def _generate_mountains(self):
        self.mountains = [
            {"x": 0, "height": 150, "color": (100, 180, 100)},
            {"x": 200, "height": 120, "color": (80, 160, 80)},
            {"x": 350, "height": 180, "color": (90, 170, 90)},
            {"x": 500, "height": 140, "color": (100, 180, 100)},
        ]
        
    def handle_input(self):
        if self.game_state == "playing":
            self.bird.jump()
        elif self.game_state == "game_over":
            self.reset()
            
    def update(self):
        if self.game_state == "playing":
            self.bird.update()
            
            self._spawn_pipes()
            
            for pipe in self.pipes:
                pipe.update()
                
            self.pipes = [pipe for pipe in self.pipes if not pipe.is_off_screen()]
            
            self._check_score()
            
            if self.bird.check_collision(self.pipes):
                self.game_state = "game_over"
                
        elif self.game_state == "game_over":
            self.bird.velocity += Config.GRAVITY
            self.bird.y += self.bird.velocity
            if self.bird.y > Config.SCREEN_HEIGHT - 80:
                self.bird.y = Config.SCREEN_HEIGHT - 80 - self.bird.height
                
        self._update_background()
        
    def _update_background(self):
        for cloud in self.clouds:
            cloud["x"] -= cloud["speed"]
            if cloud["x"] + cloud["width"] < 0:
                import random
                cloud["x"] = Config.SCREEN_WIDTH
                cloud["y"] = random.randint(50, 200)
                
        for mountain in self.mountains:
            mountain["x"] -= Config.PIPE_SPEED * 0.3
            if mountain["x"] + 200 < 0:
                mountain["x"] = Config.SCREEN_WIDTH + 100
                
        self.ground_offset += Config.PIPE_SPEED
        if self.ground_offset >= 30:
            self.ground_offset = 0
            
    def _spawn_pipes(self):
        current_time = pygame.time.get_ticks()
        if current_time - self.last_pipe_spawn > Config.PIPE_SPAWN_INTERVAL:
            self.pipes.append(Pipe(Config.SCREEN_WIDTH))
            self.last_pipe_spawn = current_time
            
    def _check_score(self):
        for pipe in self.pipes:
            if not pipe.passed and pipe.x + pipe.width < self.bird.x:
                pipe.passed = True
                self.score += 1
                
    def reset(self):
        self.bird = Bird()
        self.pipes = []
        self.score = 0
        self.game_state = "playing"
        self.last_pipe_spawn = 0
        
    def draw(self):
        self._draw_background()
        
        for pipe in self.pipes:
            pipe.draw(self.screen)
            
        self.bird.draw(self.screen)
        
        self._draw_ground()
        self._draw_score()
        
        if self.game_state == "game_over":
            self._draw_game_over()
            
    def _draw_background(self):
        gradient = pygame.Surface((Config.SCREEN_WIDTH, Config.SCREEN_HEIGHT))
        for y in range(Config.SCREEN_HEIGHT - 80):
            ratio = y / (Config.SCREEN_HEIGHT - 80)
            blue = int(235 - ratio * 50)
            pygame.draw.line(gradient, (135, 206, blue), (0, y), (Config.SCREEN_WIDTH, y))
        self.screen.blit(gradient, (0, 0))
        
        pygame.draw.circle(self.screen, (255, 255, 200), (320, 80), 40)
        pygame.draw.circle(self.screen, (255, 255, 180), (320, 80), 35)
        
        for cloud in self.clouds:
            self._draw_cloud(cloud)
            
        for mountain in self.mountains:
            self._draw_mountain(mountain)
            
    def _draw_cloud(self, cloud):
        x, y = int(cloud["x"]), int(cloud["y"])
        width = cloud["width"]
        
        pygame.draw.ellipse(self.screen, (255, 255, 255), (x, y, width, width * 0.4))
        pygame.draw.ellipse(self.screen, (255, 255, 255), (x + width * 0.2, y - 10, width * 0.6, width * 0.45))
        pygame.draw.ellipse(self.screen, (255, 255, 255), (x + width * 0.5, y, width * 0.5, width * 0.35))
        
    def _draw_mountain(self, mountain):
        x = int(mountain["x"])
        height = mountain["height"]
        color = mountain["color"]
        
        points = [
            (x, Config.SCREEN_HEIGHT - 80),
            (x + 100, Config.SCREEN_HEIGHT - 80 - height),
            (x + 200, Config.SCREEN_HEIGHT - 80)
        ]
        pygame.draw.polygon(self.screen, color, points)
        
    def _draw_ground(self):
        ground_y = Config.SCREEN_HEIGHT - 80
        pygame.draw.rect(self.screen, (139, 119, 101), (0, ground_y, Config.SCREEN_WIDTH, 80))
        
        pygame.draw.rect(self.screen, (144, 238, 144), (0, ground_y, Config.SCREEN_WIDTH, 15))
        pygame.draw.rect(self.screen, (76, 175, 80), (0, ground_y + 10, Config.SCREEN_WIDTH, 5))
        
        for i in range(-1, Config.SCREEN_WIDTH // 30 + 2):
            x = i * 30 - self.ground_offset
            pygame.draw.rect(self.screen, (160, 140, 120), (x, ground_y + 20, 15, 60))
            pygame.draw.rect(self.screen, (120, 100, 80), (x, ground_y + 20, 3, 60))
            
    def _draw_score(self):
        score_text = self.font_large.render(str(self.score), True, Config.WHITE)
        text_rect = score_text.get_rect(center=(Config.SCREEN_WIDTH // 2, 80))
        
        border_text = self.font_large.render(str(self.score), True, (50, 50, 50))
        for dx, dy in [(-2, 0), (2, 0), (0, -2), (0, 2)]:
            self.screen.blit(border_text, (text_rect.x + dx, text_rect.y + dy))
            
        self.screen.blit(score_text, text_rect)
        
    def _draw_game_over(self):
        overlay = pygame.Surface((Config.SCREEN_WIDTH, Config.SCREEN_HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 128))
        self.screen.blit(overlay, (0, 0))
        
        panel_x = Config.SCREEN_WIDTH // 2 - 140
        panel_y = Config.SCREEN_HEIGHT // 2 - 120
        panel_width = 280
        panel_height = 240
        
        pygame.draw.rect(self.screen, (255, 248, 220), (panel_x, panel_y, panel_width, panel_height))
        pygame.draw.rect(self.screen, (139, 69, 19), (panel_x, panel_y, panel_width, panel_height), 4)
        
        title_text = self.font_medium.render("游戏结束", True, Config.RED)
        title_rect = title_text.get_rect(center=(Config.SCREEN_WIDTH // 2, panel_y + 35))
        self.screen.blit(title_text, title_rect)
        
        score_title = self.font_small.render("得分", True, (100, 100, 100))
        score_title_rect = score_title.get_rect(center=(Config.SCREEN_WIDTH // 2, panel_y + 85))
        self.screen.blit(score_title, score_title_rect)
        
        final_score = self.font_large.render(str(self.score), True, (50, 50, 50))
        final_score_rect = final_score.get_rect(center=(Config.SCREEN_WIDTH // 2, panel_y + 130))
        self.screen.blit(final_score, final_score_rect)
        
        restart_text = self.font_small.render("按 空格键 或 R 重新开始", True, (80, 80, 80))
        restart_rect = restart_text.get_rect(center=(Config.SCREEN_WIDTH // 2, panel_y + 200))
        self.screen.blit(restart_text, restart_rect)
