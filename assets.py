import pygame
import os
from config import (
    CARD_WIDTH, CARD_HEIGHT, SUITS, RANKS, SUIT_SYMBOLS, SUIT_COLORS,
    WHITE, BLACK, GREEN, DARK_GREEN, LIGHT_GREEN, GRAY, LIGHT_GRAY, 
    DARK_GRAY, RED, BLUE, GOLD, SCREEN_WIDTH, SCREEN_HEIGHT
)

class AssetManager:
    def __init__(self):
        self.assets = {}
        self.fonts = {}
        self._init_fonts()
        
    def _init_fonts(self):
        font_sizes = [12, 14, 16, 18, 20, 24, 28, 32, 36, 48, 64, 72]
        for size in font_sizes:
            try:
                self.fonts[size] = pygame.font.SysFont(
                    ['segoeuisymbol', 'arial', 'microsoftyahei', 
                     'simhei', 'sans-serif'], 
                    size, bold=False
                )
            except:
                self.fonts[size] = pygame.font.Font(None, size)
        
        for size in font_sizes:
            try:
                self.fonts[f'bold_{size}'] = pygame.font.SysFont(
                    ['segoeuisymbol', 'arial', 'microsoftyahei', 
                     'simhei', 'sans-serif'], 
                    size, bold=True
                )
            except:
                self.fonts[f'bold_{size}'] = pygame.font.Font(None, size)
                
    def get_font(self, size, bold=False):
        key = f'bold_{size}' if bold else size
        if key in self.fonts:
            return self.fonts[key]
        return self.fonts.get(size, self.fonts[24])
    
    def draw_text(self, surface, text, x, y, size, color=WHITE, bold=False, center=False):
        font = self.get_font(size, bold)
        text_surface = font.render(str(text), True, color)
        text_rect = text_surface.get_rect()
        if center:
            text_rect.center = (x, y)
            surface.blit(text_surface, text_rect)
        else:
            surface.blit(text_surface, (x, y))
        return text_rect
    
    def create_card_face(self, suit, rank):
        surface = pygame.Surface((CARD_WIDTH, CARD_HEIGHT), pygame.SRCALPHA)
        color = SUIT_COLORS[suit]
        suit_symbol = SUIT_SYMBOLS[suit]
        
        pygame.draw.rect(surface, WHITE, (0, 0, CARD_WIDTH, CARD_HEIGHT), border_radius=8)
        pygame.draw.rect(surface, DARK_GRAY, (0, 0, CARD_WIDTH, CARD_HEIGHT), 2, border_radius=8)
        
        font_small = self.get_font(18, bold=True)
        font_large = self.get_font(36, bold=True)
        
        rank_text = font_small.render(rank, True, color)
        suit_text_small = font_small.render(suit_symbol, True, color)
        suit_text_large = font_large.render(suit_symbol, True, color)
        
        surface.blit(rank_text, (8, 5))
        surface.blit(suit_text_small, (8, 25))
        
        rank_text_flip = pygame.transform.rotate(rank_text, 180)
        suit_text_small_flip = pygame.transform.rotate(suit_text_small, 180)
        surface.blit(rank_text_flip, (CARD_WIDTH - 8 - rank_text.get_width(), 
                                       CARD_HEIGHT - 5 - rank_text.get_height()))
        surface.blit(suit_text_small_flip, (CARD_WIDTH - 8 - suit_text_small.get_width(),
                                            CARD_HEIGHT - 25 - suit_text_small.get_height()))
        
        large_x = (CARD_WIDTH - suit_text_large.get_width()) // 2
        large_y = (CARD_HEIGHT - suit_text_large.get_height()) // 2
        surface.blit(suit_text_large, (large_x, large_y))
        
        return surface
    
    def create_card_back(self):
        surface = pygame.Surface((CARD_WIDTH, CARD_HEIGHT), pygame.SRCALPHA)
        
        pygame.draw.rect(surface, (30, 60, 114), (0, 0, CARD_WIDTH, CARD_HEIGHT), border_radius=8)
        pygame.draw.rect(surface, GOLD, (0, 0, CARD_WIDTH, CARD_HEIGHT), 2, border_radius=8)
        
        inner_rect = (8, 8, CARD_WIDTH - 16, CARD_HEIGHT - 16)
        pygame.draw.rect(surface, (20, 40, 80), inner_rect, border_radius=4)
        
        pattern_color = (60, 100, 180)
        for i in range(3):
            for j in range(4):
                px = 15 + i * 20
                py = 20 + j * 25
                pygame.draw.circle(surface, pattern_color, (px, py), 4)
                
        font = self.get_font(28, bold=True)
        text = font.render('♠♥♦♣', True, GOLD)
        text_rect = text.get_rect(center=(CARD_WIDTH // 2, CARD_HEIGHT // 2))
        surface.blit(text, text_rect)
        
        return surface
    
    def create_empty_slot(self):
        surface = pygame.Surface((CARD_WIDTH, CARD_HEIGHT), pygame.SRCALPHA)
        
        pygame.draw.rect(surface, (0, 60, 0), (0, 0, CARD_WIDTH, CARD_HEIGHT), border_radius=8)
        pygame.draw.rect(surface, LIGHT_GREEN, (0, 0, CARD_WIDTH, CARD_HEIGHT), 2, border_radius=8)
        
        return surface
    
    def create_button(self, text, width, height, bg_color=BLUE, text_color=WHITE, 
                      hover_color=None, disabled=False):
        if hover_color is None:
            hover_color = (min(bg_color[0] + 40, 255), 
                          min(bg_color[1] + 40, 255), 
                          min(bg_color[2] + 40, 255))
        
        surface = pygame.Surface((width, height), pygame.SRCALPHA)
        
        if disabled:
            display_color = GRAY
        else:
            display_color = bg_color
            
        pygame.draw.rect(surface, display_color, (0, 0, width, height), border_radius=8)
        pygame.draw.rect(surface, WHITE if not disabled else LIGHT_GRAY, 
                        (0, 0, width, height), 2, border_radius=8)
        
        font = self.get_font(20, bold=True)
        text_surface = font.render(text, True, text_color if not disabled else DARK_GRAY)
        text_rect = text_surface.get_rect(center=(width // 2, height // 2))
        surface.blit(text_surface, text_rect)
        
        return surface
    
    def create_background(self):
        surface = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
        surface.fill(DARK_GREEN)
        
        for x in range(0, SCREEN_WIDTH, 40):
            for y in range(0, SCREEN_HEIGHT, 40):
                if (x // 40 + y // 40) % 2 == 0:
                    pygame.draw.rect(surface, (0, 90, 0), (x, y, 40, 40))
                    
        return surface
    
    def create_hint_highlight(self):
        surface = pygame.Surface((CARD_WIDTH, CARD_HEIGHT), pygame.SRCALPHA)
        pygame.draw.rect(surface, (255, 215, 0, 128), 
                        (0, 0, CARD_WIDTH, CARD_HEIGHT), 4, border_radius=8)
        return surface
    
    def generate_all_assets(self):
        self.assets['background'] = self.create_background()
        self.assets['card_back'] = self.create_card_back()
        self.assets['empty_slot'] = self.create_empty_slot()
        self.assets['hint_highlight'] = self.create_hint_highlight()
        
        self.assets['cards'] = {}
        for suit in SUITS:
            for rank in RANKS:
                key = f'{suit}_{rank}'
                self.assets['cards'][key] = self.create_card_face(suit, rank)
                
        self.assets['buttons'] = {}
        button_defs = [
            ('menu', '主菜单', 120, 40),
            ('new_game', '新游戏', 120, 40),
            ('undo', '撤销', 100, 40),
            ('hint', '提示', 100, 40),
            ('deal', '发牌', 100, 40),
            ('easy', '简单', 120, 50),
            ('medium', '中等', 120, 50),
            ('hard', '困难', 120, 50),
            ('start', '开始游戏', 160, 60),
            ('quit', '退出', 120, 40),
            ('yes', '是', 80, 40),
            ('no', '否', 80, 40),
        ]
        
        for btn_id, text, width, height in button_defs:
            self.assets['buttons'][btn_id] = {
                'normal': self.create_button(text, width, height),
                'hover': self.create_button(text, width, height, 
                                          bg_color=(0, 100, 200)),
                'disabled': self.create_button(text, width, height, disabled=True)
            }
            
        return self.assets
    
    def get_assets(self):
        return self.assets
