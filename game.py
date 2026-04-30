# -*- coding: utf-8 -*-
import pygame
import sys
from bird import Bird
from pipe import Pipe
from config import Config, Difficulty

class Game:
    def __init__(self, screen):
        self.screen = screen
        self.difficulty = None
        self.bird = None
        self.pipes = []
        self.score = 0
        self.game_state = "menu"
        self.last_pipe_spawn = 0
        self.ground_offset = 0
        self.selected_difficulty = 1
        
        self.difficulties = [
            Difficulty.EASY,
            Difficulty.NORMAL,
            Difficulty.HARD,
            Difficulty.EXTREME
        ]
        
        self.difficulty_colors = [
            (76, 175, 80),
            (33, 150, 243),
            (255, 152, 0),
            (244, 67, 54)
        ]
        
        try:
            self.font_title = pygame.font.Font("C:/Windows/Fonts/simhei.ttf", 56)
            self.font_large = pygame.font.Font("C:/Windows/Fonts/simhei.ttf", 42)
            self.font_medium = pygame.font.Font("C:/Windows/Fonts/simhei.ttf", 32)
            self.font_small = pygame.font.Font("C:/Windows/Fonts/simhei.ttf", 22)
        except:
            self.font_title = pygame.font.SysFont("arial", 56, bold=True)
            self.font_large = pygame.font.SysFont("arial", 42, bold=True)
            self.font_medium = pygame.font.SysFont("arial", 32, bold=True)
            self.font_small = pygame.font.SysFont("arial", 22, bold=True)
            
        self.clouds = []
        self._generate_clouds()
        self.mountains = []
        self._generate_mountains()
        
    def _generate_clouds(self):
        import random
        for i in range(6):
            cloud = {
                "x": random.randint(0, Config.SCREEN_WIDTH),
                "y": random.randint(50, 220),
                "width": random.randint(70, 120),
                "speed": random.uniform(0.2, 0.6)
            }
            self.clouds.append(cloud)
            
    def _generate_mountains(self):
        self.mountains = [
            {"x": 0, "height": 150, "color": (100, 180, 100)},
            {"x": 180, "height": 120, "color": (80, 160, 80)},
            {"x": 320, "height": 180, "color": (90, 170, 90)},
            {"x": 480, "height": 140, "color": (100, 180, 100)},
            {"x": 650, "height": 160, "color": (85, 165, 85)},
        ]
        
    def set_difficulty(self, index):
        self.selected_difficulty = index
        self.difficulty = self.difficulties[index]
        
    def start_game(self):
        self.difficulty = self.difficulties[self.selected_difficulty]
        self.bird = Bird(self.difficulty)
        self.pipes = []
        self.score = 0
        self.game_state = "playing"
        self.last_pipe_spawn = 0
        self.ground_offset = 0
        
    def handle_input(self, event):
        if self.game_state == "menu":
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_LEFT:
                    self.selected_difficulty = max(0, self.selected_difficulty - 1)
                elif event.key == pygame.K_RIGHT:
                    self.selected_difficulty = min(len(self.difficulties) - 1, self.selected_difficulty + 1)
                elif event.key == pygame.K_RETURN or event.key == pygame.K_SPACE:
                    self.start_game()
        elif self.game_state == "playing":
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    self.bird.jump()
        elif self.game_state == "game_over":
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE or event.key == pygame.K_r:
                    self.game_state = "menu"
                elif event.key == pygame.K_ESCAPE:
                    self.game_state = "menu"
                    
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
            if self.bird:
                self.bird.velocity += self.difficulty["gravity"]
                self.bird.y += self.bird.velocity
                if self.bird.y > Config.SCREEN_HEIGHT - 80:
                    self.bird.y = Config.SCREEN_HEIGHT - 80 - self.bird.height
                
        self._update_background()
        
    def _update_background(self):
        speed = self.difficulty["pipe_speed"] if self.difficulty else Difficulty.NORMAL["pipe_speed"]
        
        for cloud in self.clouds:
            cloud["x"] -= cloud["speed"]
            if cloud["x"] + cloud["width"] < 0:
                import random
                cloud["x"] = Config.SCREEN_WIDTH
                cloud["y"] = random.randint(50, 220)
                
        for mountain in self.mountains:
            mountain["x"] -= speed * 0.25
            if mountain["x"] + 200 < 0:
                mountain["x"] = Config.SCREEN_WIDTH + 50
                
        self.ground_offset += speed if self.game_state == "playing" else 1.5
        if self.ground_offset >= 30:
            self.ground_offset = 0
            
    def _spawn_pipes(self):
        current_time = pygame.time.get_ticks()
        interval = self.difficulty["pipe_spawn_interval"]
        min_distance = self.difficulty["min_pipe_distance"]
        
        if len(self.pipes) == 0:
            self.pipes.append(Pipe(Config.SCREEN_WIDTH + 50, self.difficulty))
            self.last_pipe_spawn = current_time
        else:
            last_pipe = self.pipes[-1]
            distance_from_last = Config.SCREEN_WIDTH - last_pipe.x
            
            if (current_time - self.last_pipe_spawn > interval and 
                distance_from_last > min_distance):
                self.pipes.append(Pipe(Config.SCREEN_WIDTH, self.difficulty))
                self.last_pipe_spawn = current_time
            
    def _check_score(self):
        for pipe in self.pipes:
            if not pipe.passed and pipe.x + pipe.width < self.bird.x:
                pipe.passed = True
                self.score += 1
                
    def reset(self):
        self.game_state = "menu"
        
    def draw(self):
        self._draw_background()
        
        if self.game_state == "menu":
            for pipe in self.pipes:
                pipe.draw(self.screen)
            self._draw_menu()
        elif self.game_state == "playing":
            for pipe in self.pipes:
                pipe.draw(self.screen)
            self.bird.draw(self.screen)
            self._draw_ground()
            self._draw_score()
        elif self.game_state == "game_over":
            for pipe in self.pipes:
                pipe.draw(self.screen)
            if self.bird:
                self.bird.draw(self.screen)
            self._draw_ground()
            self._draw_game_over()
            
    def _draw_background(self):
        gradient = pygame.Surface((Config.SCREEN_WIDTH, Config.SCREEN_HEIGHT))
        for y in range(Config.SCREEN_HEIGHT - 80):
            ratio = y / (Config.SCREEN_HEIGHT - 80)
            blue = int(240 - ratio * 60)
            pygame.draw.line(gradient, (135, 206, blue), (0, y), (Config.SCREEN_WIDTH, y))
        self.screen.blit(gradient, (0, 0))
        
        pygame.draw.circle(self.screen, (255, 255, 210), (420, 100), 45)
        pygame.draw.circle(self.screen, (255, 255, 190), (420, 100), 38)
        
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
        
        pygame.draw.rect(self.screen, (144, 238, 144), (0, ground_y, Config.SCREEN_WIDTH, 18))
        pygame.draw.rect(self.screen, (76, 175, 80), (0, ground_y + 12, Config.SCREEN_WIDTH, 6))
        
        for i in range(-1, Config.SCREEN_WIDTH // 30 + 2):
            x = i * 30 - self.ground_offset
            pygame.draw.rect(self.screen, (160, 140, 120), (x, ground_y + 22, 15, 58))
            pygame.draw.rect(self.screen, (120, 100, 80), (x, ground_y + 22, 3, 58))
            
    def _draw_score(self):
        score_text = self.font_large.render(str(self.score), True, Config.WHITE)
        text_rect = score_text.get_rect(center=(Config.SCREEN_WIDTH // 2, 90))
        
        border_text = self.font_large.render(str(self.score), True, (50, 50, 50))
        for dx, dy in [(-3, 0), (3, 0), (0, -3), (0, 3)]:
            self.screen.blit(border_text, (text_rect.x + dx, text_rect.y + dy))
            
        self.screen.blit(score_text, text_rect)
        
    def _draw_menu(self):
        self._draw_ground()
        
        overlay = pygame.Surface((Config.SCREEN_WIDTH, Config.SCREEN_HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 80))
        self.screen.blit(overlay, (0, 0))
        
        title_text = self.font_title.render("像素鸟", True, (255, 215, 0))
        title_shadow = self.font_title.render("像素鸟", True, (180, 120, 0))
        title_rect = title_text.get_rect(center=(Config.SCREEN_WIDTH // 2, 120))
        
        for dx, dy in [(-3, 3), (3, 3), (-3, -3), (3, -3)]:
            self.screen.blit(title_shadow, (title_rect.x + dx, title_rect.y + dy))
        self.screen.blit(title_text, title_rect)
        
        subtitle_text = self.font_medium.render("选择难度", True, Config.WHITE)
        subtitle_rect = subtitle_text.get_rect(center=(Config.SCREEN_WIDTH // 2, 200))
        self.screen.blit(subtitle_text, subtitle_rect)
        
        total_width = len(self.difficulties) * 110
        start_x = Config.SCREEN_WIDTH // 2 - total_width // 2
        
        for i, diff in enumerate(self.difficulties):
            btn_x = start_x + i * 110
            btn_y = 260
            btn_width = 100
            btn_height = 110
            
            color = self.difficulty_colors[i]
            is_selected = i == self.selected_difficulty
            
            if is_selected:
                pygame.draw.rect(self.screen, (255, 255, 255), (btn_x - 4, btn_y - 4, btn_width + 8, btn_height + 8), border_radius=12)
            
            pygame.draw.rect(self.screen, color, (btn_x, btn_y, btn_width, btn_height), border_radius=10)
            pygame.draw.rect(self.screen, (40, 40, 40), (btn_x, btn_y, btn_width, btn_height), 3, border_radius=10)
            
            name_text = self.font_small.render(diff["name"], True, Config.WHITE)
            name_rect = name_text.get_rect(center=(btn_x + btn_width // 2, btn_y + 30))
            self.screen.blit(name_text, name_rect)
            
            gap_text = self.font_small.render(f"间距:{diff['pipe_gap']}", True, Config.WHITE)
            gap_rect = gap_text.get_rect(center=(btn_x + btn_width // 2, btn_y + 55))
            self.screen.blit(gap_text, gap_rect)
            
            speed_text = self.font_small.render(f"速度:{diff['pipe_speed']}", True, Config.WHITE)
            speed_rect = speed_text.get_rect(center=(btn_x + btn_width // 2, btn_y + 80))
            self.screen.blit(speed_text, speed_rect)
        
        hint_text = self.font_small.render("← → 选择难度 | 空格键/回车 开始", True, Config.WHITE)
        hint_rect = hint_text.get_rect(center=(Config.SCREEN_WIDTH // 2, 420))
        self.screen.blit(hint_text, hint_rect)
        
        control_text = self.font_small.render("游戏中: 空格键跳跃", True, (220, 220, 220))
        control_rect = control_text.get_rect(center=(Config.SCREEN_WIDTH // 2, 460))
        self.screen.blit(control_text, control_rect)
        
    def _draw_game_over(self):
        overlay = pygame.Surface((Config.SCREEN_WIDTH, Config.SCREEN_HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 150))
        self.screen.blit(overlay, (0, 0))
        
        panel_x = Config.SCREEN_WIDTH // 2 - 160
        panel_y = Config.SCREEN_HEIGHT // 2 - 150
        panel_width = 320
        panel_height = 300
        
        pygame.draw.rect(self.screen, (255, 248, 220), (panel_x, panel_y, panel_width, panel_height), border_radius=15)
        pygame.draw.rect(self.screen, (139, 69, 19), (panel_x, panel_y, panel_width, panel_height), 5, border_radius=15)
        
        title_text = self.font_medium.render("游戏结束", True, Config.RED)
        title_rect = title_text.get_rect(center=(Config.SCREEN_WIDTH // 2, panel_y + 45))
        self.screen.blit(title_text, title_rect)
        
        diff_name = self.difficulty["name"] if self.difficulty else "普通"
        diff_text = self.font_small.render(f"难度: {diff_name}", True, (100, 100, 100))
        diff_rect = diff_text.get_rect(center=(Config.SCREEN_WIDTH // 2, panel_y + 85))
        self.screen.blit(diff_text, diff_rect)
        
        score_title = self.font_medium.render("得分", True, (100, 100, 100))
        score_title_rect = score_title.get_rect(center=(Config.SCREEN_WIDTH // 2, panel_y + 130))
        self.screen.blit(score_title, score_title_rect)
        
        final_score = self.font_large.render(str(self.score), True, (50, 50, 50))
        final_score_rect = final_score.get_rect(center=(Config.SCREEN_WIDTH // 2, panel_y + 180))
        self.screen.blit(final_score, final_score_rect)
        
        restart_text = self.font_small.render("按 空格键 或 R 返回菜单", True, (80, 80, 80))
        restart_rect = restart_text.get_rect(center=(Config.SCREEN_WIDTH // 2, panel_y + 250))
        self.screen.blit(restart_text, restart_rect)
