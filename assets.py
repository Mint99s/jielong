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
        
        font_priorities = [
            'microsoftyahei',
            'simhei',
            'msyh',
            'simsun',
            'arial',
            'segoeuisymbol',
            'tahoma',
            'sans-serif'
        ]
        
        for size in font_sizes:
            font_loaded = False
            for font_name in font_priorities:
                try:
                    self.fonts[size] = pygame.font.SysFont(font_name, size, bold=False)
                    font_loaded = True
                    break
                except:
                    continue
            if not font_loaded:
                self.fonts[size] = pygame.font.Font(None, size)
        
        for size in font_sizes:
            font_loaded = False
            for font_name in font_priorities:
                try:
                    self.fonts[f'bold_{size}'] = pygame.font.SysFont(font_name, size, bold=True)
                    font_loaded = True
                    break
                except:
                    continue
            if not font_loaded:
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
    
    def _draw_suit_symbol(self, surface, suit, x, y, size, color):
        if suit == 'spades':
            points = [
                (x, y - size * 0.6),
                (x + size * 0.5, y + size * 0.2),
                (x + size * 0.2, y + size * 0.15),
                (x + size * 0.2, y + size * 0.6),
                (x - size * 0.2, y + size * 0.6),
                (x - size * 0.2, y + size * 0.15),
                (x - size * 0.5, y + size * 0.2),
            ]
            pygame.draw.polygon(surface, color, points)
            stem_rect = pygame.Rect(x - size * 0.08, y + size * 0.4, size * 0.16, size * 0.3)
            pygame.draw.rect(surface, color, stem_rect)
            
        elif suit == 'hearts':
            cx, cy = x, y
            r = size * 0.35
            
            pygame.draw.circle(surface, color, (int(cx - r * 0.6), int(cy - r * 0.3)), int(r))
            pygame.draw.circle(surface, color, (int(cx + r * 0.6), int(cy - r * 0.3)), int(r))
            
            points = [
                (cx - r * 1.2, cy - r * 0.1),
                (cx, cy + r * 0.8),
                (cx + r * 1.2, cy - r * 0.1),
            ]
            pygame.draw.polygon(surface, color, points)
            
        elif suit == 'diamonds':
            points = [
                (x, y - size * 0.6),
                (x + size * 0.4, y),
                (x, y + size * 0.6),
                (x - size * 0.4, y),
            ]
            pygame.draw.polygon(surface, color, points)
            
        elif suit == 'clubs':
            cx, cy = x, y
            r = size * 0.3
            
            pygame.draw.circle(surface, color, (int(cx), int(cy - r * 0.8)), int(r))
            pygame.draw.circle(surface, color, (int(cx - r * 0.8), int(cy)), int(r))
            pygame.draw.circle(surface, color, (int(cx + r * 0.8), int(cy)), int(r))
            
            stem_rect = pygame.Rect(cx - size * 0.08, cy - size * 0.1, size * 0.16, size * 0.7)
            pygame.draw.rect(surface, color, stem_rect)
            
            pygame.draw.rect(surface, color, 
                           (cx - size * 0.3, cy + size * 0.45, size * 0.6, size * 0.15))
    
    def create_card_face(self, suit, rank):
        surface = pygame.Surface((CARD_WIDTH, CARD_HEIGHT), pygame.SRCALPHA)
        color = SUIT_COLORS[suit]
        
        pygame.draw.rect(surface, WHITE, (0, 0, CARD_WIDTH, CARD_HEIGHT), border_radius=8)
        pygame.draw.rect(surface, DARK_GRAY, (0, 0, CARD_WIDTH, CARD_HEIGHT), 2, border_radius=8)
        
        font_small = self.get_font(18, bold=True)
        
        rank_text = font_small.render(rank, True, color)
        rank_width = rank_text.get_width()
        
        surface.blit(rank_text, (8, 5))
        
        self._draw_suit_symbol(surface, suit, 14, 35, 16, color)
        
        rank_text_flip = pygame.transform.rotate(rank_text, 180)
        surface.blit(rank_text_flip, (CARD_WIDTH - 8 - rank_width, 
                                       CARD_HEIGHT - 5 - rank_text.get_height()))
        
        self._draw_suit_symbol(surface, suit, CARD_WIDTH - 14, CARD_HEIGHT - 35, 16, color)
        
        self._draw_suit_symbol(surface, suit, CARD_WIDTH // 2, CARD_HEIGHT // 2, 32, color)
        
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
        
        center_x = CARD_WIDTH // 2
        center_y = CARD_HEIGHT // 2
        
        pygame.draw.polygon(surface, GOLD, [
            (center_x, center_y - 20),
            (center_x + 15, center_y + 10),
            (center_x - 15, center_y + 10)
        ])
        
        pygame.draw.circle(surface, GOLD, (center_x - 10, center_y - 10), 6)
        pygame.draw.circle(surface, GOLD, (center_x + 10, center_y - 10), 6)
        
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
