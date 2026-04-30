# -*- coding: utf-8 -*-
import pygame
import sys
from game import Game
from config import Config

def main():
    pygame.init()
    pygame.font.init()
    
    screen = pygame.display.set_mode((Config.SCREEN_WIDTH, Config.SCREEN_HEIGHT))
    pygame.display.set_caption("像素鸟 - 按空格键跳跃")
    
    clock = pygame.time.Clock()
    game = Game(screen)
    
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            game.handle_input(event)
        
        game.update()
        game.draw()
        
        pygame.display.flip()
        clock.tick(Config.FPS)

if __name__ == "__main__":
    main()
