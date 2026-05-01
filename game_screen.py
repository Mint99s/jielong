import pygame
from game_manager import GameManager
from rules import GameRules
from config import (
    SCREEN_WIDTH, SCREEN_HEIGHT, WHITE, GOLD, RED, GREEN, 
    DARK_GRAY, LIGHT_GRAY, YELLOW, CARD_WIDTH, CARD_HEIGHT,
    DIFFICULTY
)

class GameScreen:
    def __init__(self, screen, asset_manager, assets, difficulty='medium'):
        self.screen = screen
        self.asset_manager = asset_manager
        self.assets = assets
        self.difficulty = difficulty
        
        self.game_manager = GameManager(difficulty)
        self.game_manager.start_game()
        
        self.running = True
        self.next_screen = None
        
        self.selected_card = None
        self.selected_pile = None
        self.drag_cards = []
        self.drag_start_pos = (0, 0)
        self.drag_offset = (0, 0)
        self.is_dragging = False
        
        self.show_game_over = False
        self.game_over_type = None
        
        self._init_buttons()
        
    def _init_buttons(self):
        button_y = 50
        
        self.buttons = [
            {
                'id': 'menu',
                'rect': pygame.Rect(SCREEN_WIDTH - 280, button_y, 120, 40),
                'hover': False
            },
            {
                'id': 'new_game',
                'rect': pygame.Rect(SCREEN_WIDTH - 150, button_y, 120, 40),
                'hover': False
            }
        ]
        
        button_y = SCREEN_HEIGHT - 60
        
        self.bottom_buttons = [
            {
                'id': 'undo',
                'rect': pygame.Rect(50, button_y, 100, 40),
                'hover': False
            },
            {
                'id': 'hint',
                'rect': pygame.Rect(170, button_y, 100, 40),
                'hover': False
            },
            {
                'id': 'deal',
                'rect': pygame.Rect(290, button_y, 100, 40),
                'hover': False
            }
        ]
        
        self.game_over_buttons = [
            {
                'id': 'yes',
                'rect': pygame.Rect(SCREEN_WIDTH // 2 - 100, SCREEN_HEIGHT // 2 + 60, 80, 40),
                'hover': False
            },
            {
                'id': 'no',
                'rect': pygame.Rect(SCREEN_WIDTH // 2 + 20, SCREEN_HEIGHT // 2 + 60, 80, 40),
                'hover': False
            }
        ]
        
    def handle_event(self, event):
        if event.type == pygame.QUIT:
            self.running = False
            return
            
        if self.show_game_over:
            self._handle_game_over_events(event)
            return
            
        if event.type == pygame.MOUSEMOTION:
            self._update_hover_states(event.pos)
            if self.is_dragging:
                self._update_drag_position(event.pos)
                
        if event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1:
                self._handle_mouse_down(event.pos)
                
        if event.type == pygame.MOUSEBUTTONUP:
            if event.button == 1:
                self._handle_mouse_up(event.pos)
                
        if event.type == pygame.KEYDOWN:
            self._handle_key_down(event)
            
    def _handle_game_over_events(self, event):
        if event.type == pygame.MOUSEMOTION:
            for btn in self.game_over_buttons:
                btn['hover'] = btn['rect'].collidepoint(event.pos)
                
        if event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1:
                for btn in self.game_over_buttons:
                    if btn['rect'].collidepoint(event.pos):
                        if btn['id'] == 'yes':
                            self._new_game()
                            self.show_game_over = False
                            self.game_over_type = None
                        elif btn['id'] == 'no':
                            self.next_screen = 'menu'
                            self.running = False
                            
    def _handle_key_down(self, event):
        if event.key == pygame.K_z and (event.mod & pygame.KMOD_CTRL):
            self._undo()
        elif event.key == pygame.K_SPACE:
            self._deal()
        elif event.key == pygame.K_h:
            self._hint()
        elif event.key == pygame.K_n:
            self._new_game()
            
    def _update_hover_states(self, pos):
        for btn in self.buttons:
            btn['hover'] = btn['rect'].collidepoint(pos)
            
        for btn in self.bottom_buttons:
            btn['hover'] = btn['rect'].collidepoint(pos)
            
    def _handle_mouse_down(self, pos):
        for btn in self.buttons:
            if btn['rect'].collidepoint(pos):
                if btn['id'] == 'menu':
                    self.next_screen = 'menu'
                    self.running = False
                elif btn['id'] == 'new_game':
                    self._new_game()
                return
                
        for btn in self.bottom_buttons:
            if btn['rect'].collidepoint(pos):
                if btn['id'] == 'undo':
                    self._undo()
                elif btn['id'] == 'hint':
                    self._hint()
                elif btn['id'] == 'deal':
                    self._deal()
                return
                
        if self.game_manager.stock_pile.rect.collidepoint(pos):
            self._deal()
            return
            
        card, pile = self.game_manager.get_card_at_position(pos)
        if card and pile:
            if card.face_up and card.is_valid_chain():
                self.selected_card = card
                self.selected_pile = pile
                self.drag_cards = card.get_chain()
                self.drag_start_pos = pos
                self.drag_offset = (card.x - pos[0], card.y - pos[1])
                self.is_dragging = True
                self.game_manager.clear_hint()
                
    def _update_drag_position(self, pos):
        pass
        
    def _handle_mouse_up(self, pos):
        if not self.is_dragging or not self.selected_card:
            return
            
        target_pile = self.game_manager.get_pile_at_position(pos)
        
        if target_pile and target_pile != self.selected_pile:
            success = self.game_manager.move_cards(
                self.drag_cards, self.selected_pile, target_pile
            )
            
        self.selected_card = None
        self.selected_pile = None
        self.drag_cards = []
        self.is_dragging = False
        
    def _undo(self):
        if self.game_manager.undo():
            pass
            
    def _hint(self):
        self.game_manager.get_hint()
        
    def _deal(self):
        self.game_manager.deal_from_stock()
        
    def _new_game(self):
        self.game_manager = GameManager(self.difficulty)
        self.game_manager.start_game()
        self.show_game_over = False
        self.game_over_type = None
        
    def _check_game_state(self):
        if self.game_manager.game_state == 'won':
            self.show_game_over = True
            self.game_over_type = 'won'
        elif self.game_manager.game_state == 'stuck':
            self.show_game_over = True
            self.game_over_type = 'stuck'
            
    def draw(self):
        self.screen.blit(self.assets['background'], (0, 0))
        
        self.game_manager.update()
        
        self._check_game_state()
        
        self._draw_piles()
        
        self._draw_hint_highlight()
        
        if self.is_dragging and self.drag_cards:
            self._draw_dragging_cards()
            
        self._draw_ui()
        
        self._draw_buttons()
        
        if self.show_game_over:
            self._draw_game_over()
            
        pygame.display.flip()
        
    def _draw_piles(self):
        for pile in self.game_manager.foundation_piles:
            pile.draw(self.screen, self.assets)
            
        self.game_manager.stock_pile.draw(self.screen, self.assets)
        
        for pile in self.game_manager.tableau_piles:
            if self.is_dragging and pile == self.selected_pile:
                continue
            pile.draw(self.screen, self.assets)
            
    def _draw_hint_highlight(self):
        if self.game_manager.hint_data:
            hint = self.game_manager.hint_data
            
            if hint['type'] == 'move':
                from_idx = hint['from_pile']
                to_idx = hint['to_pile']
                card = hint['card']
                
                from_pile = self.game_manager.tableau_piles[from_idx]
                to_pile = self.game_manager.tableau_piles[to_idx]
                
                if card in from_pile.cards:
                    pygame.draw.rect(self.screen, YELLOW, 
                                   (card.x - 2, card.y - 2, CARD_WIDTH + 4, CARD_HEIGHT + 4), 3)
                    
                    chain = card.get_chain()
                    for i, c in enumerate(chain[1:], 1):
                        offset_y = i * 30
                        pygame.draw.rect(self.screen, YELLOW,
                                       (c.x - 2, c.y - 2, CARD_WIDTH + 4, CARD_HEIGHT + 4), 3)
                                       
                pygame.draw.rect(self.screen, GREEN,
                               (to_pile.x - 2, to_pile.y - 2, CARD_WIDTH + 4, CARD_HEIGHT + 4), 3)
                               
            elif hint['type'] == 'flip':
                pile_idx = hint['pile']
                card = hint['card']
                pile = self.game_manager.tableau_piles[pile_idx]
                
                pygame.draw.rect(self.screen, YELLOW,
                               (card.x - 2, card.y - 2, CARD_WIDTH + 4, CARD_HEIGHT + 4), 3)
                               
    def _draw_dragging_cards(self):
        mouse_pos = pygame.mouse.get_pos()
        for i, card in enumerate(self.drag_cards):
            draw_x = mouse_pos[0] + self.drag_offset[0]
            draw_y = mouse_pos[1] + self.drag_offset[1] + i * 30
            card_surface = self.assets['cards'][f'{card.suit}_{card.rank}']
            self.screen.blit(card_surface, (draw_x, draw_y))
            
    def _draw_ui(self):
        self.asset_manager.draw_text(
            self.screen, '时间:', 50, 55, 20, WHITE
        )
        self.asset_manager.draw_text(
            self.screen, self.game_manager.get_formatted_time(), 120, 55, 20, GOLD, bold=True
        )
        
        self.asset_manager.draw_text(
            self.screen, '步数:', 220, 55, 20, WHITE
        )
        self.asset_manager.draw_text(
            self.screen, str(self.game_manager.moves), 290, 55, 20, GOLD, bold=True
        )
        
        self.asset_manager.draw_text(
            self.screen, f'难度: {DIFFICULTY[self.difficulty]["name"]}', 400, 55, 20, WHITE
        )
        
        stock_count = len(self.game_manager.stock_pile.cards)
        self.asset_manager.draw_text(
            self.screen, f'剩余: {stock_count}', 
            self.game_manager.stock_pile.x, self.game_manager.stock_pile.y + CARD_HEIGHT + 10, 
            16, WHITE
        )
        
    def _draw_buttons(self):
        for btn in self.buttons:
            if btn['hover']:
                self.screen.blit(self.assets['buttons'][btn['id']]['hover'], btn['rect'].topleft)
            else:
                self.screen.blit(self.assets['buttons'][btn['id']]['normal'], btn['rect'].topleft)
                
        for btn in self.bottom_buttons:
            if btn['hover']:
                self.screen.blit(self.assets['buttons'][btn['id']]['hover'], btn['rect'].topleft)
            else:
                self.screen.blit(self.assets['buttons'][btn['id']]['normal'], btn['rect'].topleft)
                
    def _draw_game_over(self):
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 180))
        self.screen.blit(overlay, (0, 0))
        
        center_x = SCREEN_WIDTH // 2
        center_y = SCREEN_HEIGHT // 2
        
        if self.game_over_type == 'won':
            title = '恭喜你赢了!'
            title_color = GOLD
        else:
            title = '游戏卡住了'
            title_color = RED
            
        self.asset_manager.draw_text(
            self.screen, title, center_x, center_y - 80, 48, title_color, bold=True, center=True
        )
        
        if self.game_over_type == 'won':
            self.asset_manager.draw_text(
                self.screen, f'用时: {self.game_manager.get_formatted_time()}', 
                center_x, center_y - 20, 28, WHITE, center=True
            )
            self.asset_manager.draw_text(
                self.screen, f'步数: {self.game_manager.moves}', 
                center_x, center_y + 15, 28, WHITE, center=True
            )
            
        self.asset_manager.draw_text(
            self.screen, '再来一局?', center_x, center_y + 40, 24, WHITE, center=True
        )
        
        for btn in self.game_over_buttons:
            if btn['hover']:
                self.screen.blit(self.assets['buttons'][btn['id']]['hover'], btn['rect'].topleft)
            else:
                self.screen.blit(self.assets['buttons'][btn['id']]['normal'], btn['rect'].topleft)
                
    def run(self):
        self.running = True
        self.next_screen = None
        
        clock = pygame.time.Clock()
        
        while self.running:
            for event in pygame.event.get():
                self.handle_event(event)
                
            self.draw()
            clock.tick(60)
            
        return self.next_screen
