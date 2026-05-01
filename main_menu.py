import pygame
from config import SCREEN_WIDTH, SCREEN_HEIGHT, WHITE, GOLD, DARK_GREEN, GREEN, RED, BLUE

class MainMenu:
    def __init__(self, screen, asset_manager, assets):
        self.screen = screen
        self.asset_manager = asset_manager
        self.assets = assets
        self.selected_difficulty = 'medium'
        self.running = True
        self.next_screen = None
        
        self._init_buttons()
        
    def _init_buttons(self):
        center_x = SCREEN_WIDTH // 2
        
        self.difficulty_buttons = [
            {
                'id': 'easy',
                'rect': pygame.Rect(center_x - 220, 350, 120, 50),
                'hover': False
            },
            {
                'id': 'medium',
                'rect': pygame.Rect(center_x - 60, 350, 120, 50),
                'hover': False
            },
            {
                'id': 'hard',
                'rect': pygame.Rect(center_x + 100, 350, 120, 50),
                'hover': False
            }
        ]
        
        self.action_buttons = [
            {
                'id': 'start',
                'rect': pygame.Rect(center_x - 80, 450, 160, 60),
                'hover': False
            },
            {
                'id': 'quit',
                'rect': pygame.Rect(center_x - 60, 550, 120, 40),
                'hover': False
            }
        ]
        
    def handle_event(self, event):
        if event.type == pygame.QUIT:
            self.running = False
            return
            
        if event.type == pygame.MOUSEMOTION:
            self._update_hover_states(event.pos)
            
        if event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1:
                self._handle_click(event.pos)
                
    def _update_hover_states(self, pos):
        for btn in self.difficulty_buttons:
            btn['hover'] = btn['rect'].collidepoint(pos)
            
        for btn in self.action_buttons:
            btn['hover'] = btn['rect'].collidepoint(pos)
            
    def _handle_click(self, pos):
        for btn in self.difficulty_buttons:
            if btn['rect'].collidepoint(pos):
                self.selected_difficulty = btn['id']
                
        for btn in self.action_buttons:
            if btn['rect'].collidepoint(pos):
                if btn['id'] == 'start':
                    self.next_screen = 'game'
                    self.running = False
                elif btn['id'] == 'quit':
                    self.running = False
                    
    def draw(self):
        self.screen.blit(self.assets['background'], (0, 0))
        
        self._draw_title()
        
        self._draw_difficulty_buttons()
        
        self._draw_action_buttons()
        
        self._draw_hint_text()
        
        pygame.display.flip()
        
    def _draw_title(self):
        center_x = SCREEN_WIDTH // 2
        
        self.asset_manager.draw_text(
            self.screen, '蜘蛛纸牌', center_x, 150, 72, GOLD, bold=True, center=True
        )
        
        self.asset_manager.draw_text(
            self.screen, 'Spider Solitaire', center_x, 230, 36, WHITE, center=True
        )
        
    def _draw_difficulty_buttons(self):
        center_x = SCREEN_WIDTH // 2
        
        self.asset_manager.draw_text(
            self.screen, '选择难度:', center_x, 320, 24, WHITE, center=True
        )
        
        for btn in self.difficulty_buttons:
            is_selected = btn['id'] == self.selected_difficulty
            is_hover = btn['hover']
            
            if is_selected:
                if is_hover:
                    self.screen.blit(self.assets['buttons'][btn['id']]['hover'], btn['rect'].topleft)
                else:
                    self.screen.blit(self.assets['buttons'][btn['id']]['normal'], btn['rect'].topleft)
                pygame.draw.rect(self.screen, GOLD, btn['rect'], 3, border_radius=8)
            else:
                if is_hover:
                    self.screen.blit(self.assets['buttons'][btn['id']]['hover'], btn['rect'].topleft)
                else:
                    self.screen.blit(self.assets['buttons'][btn['id']]['normal'], btn['rect'].topleft)
                    
    def _draw_action_buttons(self):
        for btn in self.action_buttons:
            if btn['hover']:
                self.screen.blit(self.assets['buttons'][btn['id']]['hover'], btn['rect'].topleft)
            else:
                self.screen.blit(self.assets['buttons'][btn['id']]['normal'], btn['rect'].topleft)
                
    def _draw_hint_text(self):
        center_x = SCREEN_WIDTH // 2
        
        if self.selected_difficulty == 'easy':
            desc = '1种花色，最容易上手'
        elif self.selected_difficulty == 'medium':
            desc = '2种花色，中等难度'
        else:
            desc = '4种花色，挑战极限'
            
        self.asset_manager.draw_text(
            self.screen, desc, center_x, 420, 18, (200, 200, 200), center=True
        )
        
        self.asset_manager.draw_text(
            self.screen, '操作提示: 拖拽卡牌移动，点击提示按钮获得帮助', 
            center_x, 650, 16, (150, 150, 150), center=True
        )
        
        self.asset_manager.draw_text(
            self.screen, '按Ctrl+Z撤销，按空格键发牌', 
            center_x, 680, 16, (150, 150, 150), center=True
        )
        
    def run(self):
        self.running = True
        self.next_screen = None
        
        while self.running:
            for event in pygame.event.get():
                self.handle_event(event)
                
            self.draw()
            
        return self.next_screen
