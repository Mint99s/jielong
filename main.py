import pygame
import sys
import os

os.chdir(os.path.dirname(os.path.abspath(__file__)))

from config import SCREEN_WIDTH, SCREEN_HEIGHT, FPS
from assets import AssetManager
from main_menu import MainMenu
from game_screen import GameScreen

def main():
    pygame.init()
    
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    pygame.display.set_caption('蜘蛛纸牌 - Spider Solitaire')
    
    icon = pygame.Surface((32, 32), pygame.SRCALPHA)
    pygame.draw.rect(icon, (30, 60, 114), (0, 0, 32, 32), border_radius=4)
    pygame.display.set_icon(icon)
    
    clock = pygame.time.Clock()
    
    asset_manager = AssetManager()
    assets = asset_manager.generate_all_assets()
    
    current_screen = 'menu'
    selected_difficulty = 'medium'
    
    while True:
        if current_screen == 'menu':
            menu = MainMenu(screen, asset_manager, assets)
            result = menu.run()
            
            if result == 'game':
                selected_difficulty = menu.selected_difficulty
                current_screen = 'game'
            else:
                break
                
        elif current_screen == 'game':
            game = GameScreen(screen, asset_manager, assets, selected_difficulty)
            result = game.run()
            
            if result == 'menu':
                current_screen = 'menu'
            else:
                break
                
        else:
            break
            
    pygame.quit()
    sys.exit()

if __name__ == '__main__':
    main()
